"""Tests for the DevTools client the browser checks use."""

import gzip
import json
import socket
import struct
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from devtools import CDPClient, PackedHandler, serve, stop_browser


def server_frame(opcode, payload):
    """Encode one short unmasked frame, as Chrome sends it."""
    return struct.pack("!BB", 0x80 | opcode, len(payload)) + payload


class TestPackedPages(unittest.TestCase):
    """Speed is measured with the pages as small as Cloudflare sends them."""

    def fetch(self, origin, address, **headers):
        """The body of one answer, and how it was packed."""
        with urllib.request.urlopen(urllib.request.Request(origin + address, headers=headers), timeout=5) as answer:
            return answer.read(), answer.headers["Content-Encoding"], answer.headers["Content-Type"]

    def test_text_is_packed_and_a_picture_is_not(self):
        """A visitor who cannot unpack gets the text as it is. A page that is missing stays missing."""
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "tour").mkdir()
            Path(folder, "tour/index.html").write_bytes(b"<p>Hello</p>" * 50)
            Path(folder, "a.webp").write_bytes(b"picture")
            with serve(Path(folder), PackedHandler) as origin:
                body, packed, kind = self.fetch(origin, "/tour/", **{"Accept-Encoding": "gzip, br"})
                self.assertEqual((gzip.decompress(body), packed, kind), (b"<p>Hello</p>" * 50, "gzip", "text/html"))
                self.assertLess(len(body), 100)
                self.assertEqual(self.fetch(origin, "/tour/")[:2], (b"<p>Hello</p>" * 50, None))
                self.assertEqual(self.fetch(origin, "/a.webp", **{"Accept-Encoding": "gzip"})[:2], (b"picture", None))
                with self.assertRaisesRegex(urllib.error.HTTPError, "404"):
                    self.fetch(origin, "/gone/", **{"Accept-Encoding": "gzip"})


class TestKeepAlive(unittest.TestCase):
    """Chrome drops a client that never answers its pings."""

    def test_ping_is_answered_with_its_own_payload(self):
        """RFC 6455 section 5.5.3: a pong echoes the ping, masked by the client."""
        near, far = socket.socketpair()
        self.addCleanup(near.close)
        self.addCleanup(far.close)
        far.settimeout(2)
        client = CDPClient.__new__(CDPClient)
        client.sock, client._buf, client._id = near, b"", 0
        far.sendall(server_frame(0x9, b"alive") + server_frame(0x1, json.dumps({"id": 1}).encode()))
        self.assertEqual(client._recv_message(), {"id": 1})
        reply = far.recv(64)
        self.assertEqual(reply[:2], bytes([0x8A, 0x80 | 5]))
        self.assertEqual(bytes(b ^ reply[2 + i % 4] for i, b in enumerate(reply[6:])), b"alive")


HELPER = """
import pathlib, sys, time
end = time.monotonic() + 5
while time.monotonic() < end:
    pathlib.Path(sys.argv[1], "beat").write_text(str(time.monotonic()))
    time.sleep(0.01)
"""
BROWSER = """
import subprocess, sys, time
subprocess.Popen([sys.executable, "-c", sys.argv[2], sys.argv[1]])
time.sleep(30)
"""


class TestStopBrowser(unittest.TestCase):
    """Chrome's helper processes outlive its main process and keep writing to the profile."""

    def test_helpers_have_stopped_writing_when_it_returns(self):
        """A profile that is still being written to cannot be deleted reliably."""
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            beat = Path(profile, "beat")
            proc = subprocess.Popen([sys.executable, "-c", BROWSER, profile, HELPER], start_new_session=True)
            deadline = time.monotonic() + 10
            while not beat.exists() and time.monotonic() < deadline:
                time.sleep(0.01)
            self.assertTrue(beat.exists(), "the helper never started")
            stop_browser(proc)
            beat.unlink(missing_ok=True)
            time.sleep(0.2)
            self.assertFalse(beat.exists(), "a helper is still writing to the profile")


if __name__ == "__main__":
    unittest.main()
