"""A standard-library Chrome DevTools client and the local server the browser checks use."""

from __future__ import annotations

import base64
import contextlib
import gzip
import http.server
import json
import os
import re
import shutil
import signal
import socket
import struct
import subprocess
import tempfile
import threading
import time
import urllib.request
from pathlib import Path


class CDPClient:
    """Talk to a browser over its debugging socket, with nothing but the standard library."""

    def __init__(self, ws_url: str) -> None:
        m = re.match(r"^ws://([^:/]+):(\d+)(/.*)$", ws_url)
        if not m:
            raise ValueError(f"Unsupported ws_url: {ws_url}")
        host, port, path = m.group(1), int(m.group(2)), m.group(3)
        self.sock = socket.create_connection((host, port), timeout=15)
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode("ascii"))
        resp = b""
        while b"\r\n\r\n" not in resp:
            chunk = self.sock.recv(4096)
            if not chunk:
                self.close()
                raise RuntimeError("WebSocket handshake failed")
            resp += chunk
        if b"101 " not in resp.split(b"\r\n", 1)[0]:
            self.close()
            raise RuntimeError(f"WebSocket upgrade rejected: {resp[:120]!r}")
        self._buf = resp.split(b"\r\n\r\n", 1)[1]
        self._id = 0

    def _recv_exact(self, n: int) -> bytes:
        while len(self._buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("WebSocket closed")
            self._buf += chunk
        out, self._buf = self._buf[:n], self._buf[n:]
        return out

    def _send_text(self, text: str) -> None:
        self._send_frame(0x1, text.encode("utf-8"))

    def _send_frame(self, opcode: int, payload: bytes) -> None:
        mask = os.urandom(4)
        length = len(payload)
        header = bytearray([0x80 | opcode])
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _recv_message(self) -> dict:
        chunks = bytearray()
        while True:
            b1, b2 = self._recv_exact(2)
            fin = (b1 & 0x80) != 0
            opcode = b1 & 0x0F
            masked = (b2 & 0x80) != 0
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._recv_exact(8))[0]
            mask = self._recv_exact(4) if masked else b""
            data = self._recv_exact(length)
            if masked:
                data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
            if opcode == 0x8:
                raise EOFError("WebSocket close frame")
            if opcode == 0x9:
                self._send_frame(0xA, data)
                continue
            chunks.extend(data)
            if fin:
                return json.loads(chunks.decode("utf-8"))

    def call(self, method: str, params: dict | None = None) -> dict:
        """Send one command, and wait for its answer."""
        self._id += 1
        cid = self._id
        self._send_text(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            msg = self._recv_message()
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} error: {msg['error']}")
                return msg.get("result", {})

    def close(self) -> None:
        """Hang up."""
        with contextlib.suppress(OSError):
            self.sock.close()


def find_browser() -> str | None:
    """The first Chrome or Chromium on this computer, if there is one."""
    candidates = [
        shutil.which("google-chrome-stable"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for c in candidates:
        if c and Path(c).is_file():
            return c
    return None


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serve the built site without logging each request."""

    def log_message(self, format: str, *args) -> None:
        """Discard the access log."""


class PackedHandler(QuietHandler):
    """Also pack text for the way, as Cloudflare does. Speed is measured with it."""

    protocol_version = "HTTP/1.1"
    TEXT = frozenset({".html", ".css", ".js", ".json", ".svg", ".xml", ".txt", ".md"})

    def do_GET(self) -> None:
        """Answer with a packed text, or with the file as it is."""
        path = Path(self.translate_path(self.path))
        path = path / "index.html" if path.is_dir() and self.path.partition("?")[0].endswith("/") else path
        if path.suffix not in self.TEXT or not path.is_file() or "gzip" not in self.headers.get("Accept-Encoding", ""):
            super().do_GET()
            return
        packed = gzip.compress(path.read_bytes())
        self.send_response(200)
        for name, value in {
            "Content-Type": self.guess_type(str(path)),
            "Content-Encoding": "gzip",
            "Content-Length": str(len(packed)),
        }.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(packed)


class LocalServer(http.server.ThreadingHTTPServer):
    """A server where many connections can wait: a busy computer answers late, and five places are too few."""

    request_queue_size = 128


@contextlib.contextmanager
def serve(directory: Path, answer=QuietHandler):
    """Serve a directory on an ephemeral localhost port and yield its origin."""

    def handler(*args, **kwargs):
        """Bind the handler to the requested directory."""
        return answer(*args, directory=str(directory), **kwargs)

    server = LocalServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


def page_socket(profile_dir: str) -> str | None:
    """Read the address of the first page target once Chrome has published its port."""
    try:
        port_lines = Path(profile_dir, "DevToolsActivePort").read_text().splitlines()
        if not port_lines:
            return None
        with urllib.request.urlopen(f"http://127.0.0.1:{int(port_lines[0])}/json/list", timeout=1) as resp:
            pages = json.load(resp)
    except (OSError, ValueError):
        return None
    return next((p["webSocketDebuggerUrl"] for p in pages if p.get("type") == "page" and p.get("webSocketDebuggerUrl")), None)


def wait_for_page(proc: subprocess.Popen, profile_dir: str) -> str:
    """Wait up to 30 seconds for a page target, failing early if Chrome exits."""
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"Headless browser exited during startup with code {proc.returncode}")
        if ws_url := page_socket(profile_dir):
            return ws_url
        time.sleep(0.1)
    raise RuntimeError("Could not connect to headless Chrome CDP")


def group_is_alive(pgid: int) -> bool:
    """Say whether a process group still has a running member."""
    try:
        os.killpg(pgid, 0)
    except (ProcessLookupError, PermissionError):  # macOS answers EPERM once only zombies are left
        return False
    return True


def stop_browser(proc: subprocess.Popen) -> None:
    """Stop Chrome and its helpers, which outlive it and keep writing to the profile.

    The process must lead its own group (`start_new_session=True`).
    """
    proc.terminate()
    with contextlib.suppress(subprocess.TimeoutExpired):
        proc.wait(timeout=3)
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(proc.pid, signal.SIGKILL)
    proc.wait()
    deadline = time.monotonic() + 10
    while group_is_alive(proc.pid):
        if time.monotonic() > deadline:
            raise RuntimeError("Chrome's helper processes did not stop")
        time.sleep(0.02)


@contextlib.contextmanager
def headless_page(browser: str):
    """Start Chrome with a throwaway profile and yield a client for its first page.

    It reaches this computer only, so that no check waits for the internet.
    """
    with tempfile.TemporaryDirectory() as profile_dir:
        proc = subprocess.Popen(
            [
                browser,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--disable-dev-shm-usage",
                "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1",
                "--remote-debugging-port=0",
                f"--user-data-dir={profile_dir}",
                "about:blank",
            ],
            stdout=subprocess.DEVNULL,
            stderr=None,
            start_new_session=True,
        )
        try:
            cdp = CDPClient(wait_for_page(proc, profile_dir))
            cdp.call("Page.enable")
            cdp.call("Runtime.enable")
            yield cdp
            cdp.close()
        finally:
            stop_browser(proc)


def wait_until_loaded(cdp: CDPClient, url: str, timeout: float = 15) -> None:
    """Poll for the load event, which also works on a page whose own scripts are off."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        state = cdp.call("Runtime.evaluate", {"expression": "document.readyState", "returnByValue": True})
        if state.get("result", {}).get("value") == "complete":
            return
        time.sleep(0.02)
    raise RuntimeError(f"{url} did not finish loading in {timeout} seconds")
