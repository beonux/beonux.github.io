"""Run the browser checks against a pretend Chrome: a real process that speaks the DevTools protocol."""

import contextlib
import io
import json
import os
import socket
import struct
import sys
import threading
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

from support import folder, load, write

browser_audit = load("browser_audit")
devtools = load("devtools")
# Chrome publishes its port in the profile folder, lists its pages, and answers calls with what it was asked.
CHROME = """#!{python}
import base64, hashlib, json, pathlib, socket, struct, sys
profile = pathlib.Path(next(a for a in sys.argv if a.startswith("--user-data-dir=")).split("=", 1)[1])
server = socket.create_server(("127.0.0.1", 0))
port = server.getsockname()[1]
(profile / "DevToolsActivePort").write_text("")
(profile / "DevToolsActivePort").write_text(str(port) + chr(10) + "/devtools")
def exact(sock, size):
    data = b""
    while len(data) < size:
        part = sock.recv(size - len(data))
        if not part:
            sys.exit()
        data += part
    return data
def answer(sock, call):
    body = json.dumps({{"id": call["id"], "result": {{"method": call["method"], "size": len(json.dumps(call["params"]))}}}}).encode()
    if call["method"] == "Fail":
        body = json.dumps({{"id": call["id"], "error": "no such method"}}).encode()
    sock.sendall(b"\\x81\\x02{{}}" + struct.pack("!BBH", 0x81, 126, len(body)) + body)
while True:
    sock, _ = server.accept()
    request = sock.recv(4096)
    if b"/json/list" in request:
        body = json.dumps([{{"type": "worker", "webSocketDebuggerUrl": "ws://worker/"}}, {{"type": "page"}}, {{"type": "page", "webSocketDebuggerUrl": f"ws://127.0.0.1:{{port}}/page"}}]).encode()
        sock.sendall(b"HTTP/1.1 200 OK\\r\\nContent-Length: %d\\r\\n\\r\\n" % len(body) + body)
        sock.close()
        continue
    sock.sendall(b"HTTP/1.1 101 Switching Protocols\\r\\n\\r\\n")
    while True:
        size = exact(sock, 2)[1] & 0x7F
        size = struct.unpack("!H", exact(sock, 2))[0] if size == 126 else struct.unpack("!Q", exact(sock, 8))[0] if size == 127 else size
        mask = exact(sock, 4)
        answer(sock, json.loads(bytes(b ^ mask[i % 4] for i, b in enumerate(exact(sock, size)))))
"""


class TestSession(unittest.TestCase):
    """Start the browser, talk to it and stop it."""

    def browser(self, code):
        """Write a program to start in place of Chrome."""
        path = write(folder(self) / "chrome", code.format(python=sys.executable))
        path.chmod(0o755)
        return str(path)

    def test_calls_of_every_size_are_answered(self):
        """The three frame lengths of RFC 6455 arrive whole, and an event in between is passed over."""
        with devtools.headless_page(self.browser(CHROME)) as cdp:
            for size in (10, 1000, 70000):
                with self.subTest(size=size):
                    self.assertEqual(cdp.call("Echo", {"a": "x" * size}), {"method": "Echo", "size": size + 9})
            with self.assertRaisesRegex(RuntimeError, "CDP Fail error: no such method"):
                cdp.call("Fail")

    def test_a_browser_that_stops_at_once_is_reported(self):
        """Its exit code is named, so nobody waits 30 seconds."""
        with (
            self.assertRaisesRegex(RuntimeError, "exited during startup with code 3"),
            devtools.headless_page(self.browser("#!/bin/sh\nexit 3\n")),
        ):
            self.fail("no page exists")

    def test_a_browser_without_a_page_is_given_up(self):
        """Waiting ends."""
        process = mock.Mock(**{"poll.return_value": None})
        with (
            mock.patch.object(devtools.time, "monotonic", side_effect=[0, 1, 31]),
            mock.patch.object(devtools.time, "sleep"),
            self.assertRaisesRegex(RuntimeError, "Could not connect"),
        ):
            devtools.wait_for_page(process, str(folder(self)))

    def test_an_unfinished_port_file_is_not_a_page(self):
        """Chrome creates the file before it writes the port."""
        profile = folder(self)
        write(profile / "DevToolsActivePort", "")
        self.assertIsNone(devtools.page_socket(str(profile)))

    def test_a_group_is_alive_while_one_member_runs(self):
        """The test itself is running. A group that never existed is not."""
        self.assertTrue(devtools.group_is_alive(os.getpgrp()))
        with mock.patch.object(devtools.os, "killpg", side_effect=ProcessLookupError):
            self.assertFalse(devtools.group_is_alive(1))

    def test_the_wait_ends_when_the_last_helper_stops(self):
        """Two looks find a helper, and the third finds none."""
        with (
            mock.patch.object(devtools, "group_is_alive", side_effect=[True, True, False]) as looks,
            mock.patch.object(devtools.os, "killpg"),
            mock.patch.object(devtools.time, "sleep") as pause,
        ):
            devtools.stop_browser(mock.Mock(pid=1))
        self.assertEqual((looks.call_count, pause.call_count), (3, 2))

    def test_helpers_that_do_not_stop_are_reported(self):
        """The profile would still be in use."""
        with (
            mock.patch.object(devtools, "group_is_alive", return_value=True),
            mock.patch.object(devtools.os, "killpg"),
            mock.patch.object(devtools.time, "monotonic", side_effect=[0, 5, 11]),
            mock.patch.object(devtools.time, "sleep"),
            self.assertRaisesRegex(RuntimeError, "helper processes did not stop"),
        ):
            devtools.stop_browser(mock.Mock(pid=1))

    def test_the_first_installed_browser_is_used(self):
        """Without any, the checks are told so."""
        chrome = self.browser(CHROME)
        with mock.patch.object(devtools.shutil, "which", side_effect=lambda name: chrome if name == "chromium" else None):
            self.assertEqual(devtools.find_browser(), chrome)
        with (
            mock.patch.object(devtools.shutil, "which", return_value=None),
            mock.patch.object(devtools.Path, "is_file", return_value=False),
        ):
            self.assertIsNone(devtools.find_browser())


class TestConnection(unittest.TestCase):
    """Refuse a connection that is not a DevTools socket."""

    def connect(self, reply):
        """Connect to a server that gives one reply."""
        server = socket.create_server(("127.0.0.1", 0))
        self.addCleanup(server.close)

        def serve():
            """Answer once."""
            peer, _address = server.accept()
            with peer:
                peer.recv(4096)
                peer.sendall(reply)

        thread = threading.Thread(target=serve)
        thread.start()
        self.addCleanup(thread.join)
        client = devtools.CDPClient(f"ws://127.0.0.1:{server.getsockname()[1]}/")
        self.addCleanup(client.close)
        return client

    def test_bad_addresses_and_replies_are_refused(self):
        """Another scheme, silence and an ordinary web page."""
        with self.assertRaisesRegex(ValueError, "Unsupported ws_url"):
            devtools.CDPClient("http://127.0.0.1/")
        with self.assertRaisesRegex(RuntimeError, "handshake failed"):
            self.connect(b"")
        with self.assertRaisesRegex(RuntimeError, "upgrade rejected"):
            self.connect(b"HTTP/1.1 200 OK\r\n\r\n")

    def test_a_closed_connection_is_an_end_not_a_message(self):
        """The caller starts the browser again after either ending."""
        opened = b"HTTP/1.1 101 Switching Protocols\r\n\r\n"
        with self.assertRaisesRegex(EOFError, "WebSocket closed"):
            self.connect(opened)._recv_message()
        with self.assertRaisesRegex(EOFError, "close frame"):
            self.connect(opened + b"\x88\x00")._recv_message()

    def test_long_masked_and_split_messages_are_read(self):
        """All are allowed by RFC 6455."""
        opened, long = b"HTTP/1.1 101 Switching Protocols\r\n\r\n", json.dumps({"a": "x" * 66000}).encode()
        masked = bytes(b ^ b"abcd"[i % 4] for i, b in enumerate(b"[1234567]"))
        self.assertEqual(len(self.connect(opened + struct.pack("!BBQ", 0x81, 127, len(long)) + long)._recv_message()["a"]), 66000)
        self.assertEqual(self.connect(opened + b"\x81\x89abcd" + masked)._recv_message(), [1234567])
        self.assertEqual(self.connect(opened + b"\x01\x01[" + b"\x80\x02" + b"2]")._recv_message(), [2])


class Recorder:
    """Answer the audit's calls and keep their order."""

    def __init__(self, scan=None, search=None):
        """Choose the answers of the two scripts that can fail."""
        self.calls, self.scan, self.search = [], scan or {"result": {"value": {"passed": 1}}}, search or {"result": {"value": {"ok": True}}}

    def call(self, method, params):
        """Return what a healthy page would."""
        self.calls.append((method, params))
        return {
            "location.href": {"result": {"value": "http://site/"}},
            "document.readyState": {"result": {"value": "complete"}},
            browser_audit.LAYOUT_JS: {"result": {"value": {"h1Count": 1}}},
            browser_audit.SEARCH_JS: self.search,
            browser_audit.ACCESSIBILITY_JS: self.scan,
        }.get(params.get("expression"), {})


@mock.patch.object(browser_audit.time, "sleep", new=lambda _seconds: None)
class TestAudit(unittest.TestCase):
    """Measure pages in every view and theme."""

    def test_a_page_is_measured_in_three_views_and_two_themes(self):
        """The phone view without scripts has no accessibility scan, since the scanner is a script."""
        browser = Recorder()
        views = browser_audit.inspect_route(browser, "http://site", "/tour/", "axe")
        self.assertEqual(
            {mode: sorted(view) for mode, view in views.items()},
            {"mobile": ["accessibility", "h1Count", "search"], "mobile_nojs": ["h1Count"], "desktop": ["accessibility", "h1Count"]},
        )
        self.assertEqual(sorted(views["desktop"]["accessibility"]), ["dark", "light"])
        self.assertEqual([p["value"] for m, p in browser.calls if m == "Emulation.setScriptExecutionDisabled"], [False, True, False])
        self.assertEqual(
            [
                (p["width"], p["height"], p["deviceScaleFactor"], p["mobile"])
                for m, p in browser.calls
                if m == "Emulation.setDeviceMetricsOverride"
            ],
            [(390, 844, 1, True), (390, 844, 1, True), (1440, 900, 1, False)],
        )

    def test_failed_scans_and_searches_are_reported(self):
        """The page is named."""
        failed = {"result": {"description": "TypeError"}, "exceptionDetails": {}}
        with self.assertRaisesRegex(RuntimeError, "Accessibility scan failed on http://site/: TypeError"):
            browser_audit.audit_themes(Recorder(scan=failed), "axe")
        with self.assertRaisesRegex(RuntimeError, "Search regression on /fr/"):
            browser_audit.inspect_route(Recorder(search=failed), "http://site", "/fr/", None)

    def test_a_browser_that_ends_early_is_started_again_once(self):
        """Every route is still measured, three at a time."""
        batches, routes = [], ["/a/", "/b/", "/c/", "/d/"]

        def check(_public, batch, _axe):
            """End early the first time."""
            batches.append(batch)
            if len(batches) == 1:
                raise EOFError
            return dict.fromkeys(batch, "seen")

        with mock.patch.object(browser_audit, "run_browser_checks", check), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(browser_audit.measure(Path(), routes), dict.fromkeys(routes, "seen"))
        self.assertEqual(batches, [routes[:3], routes[:3], routes[3:]])

    def test_the_built_site_is_served_to_the_browser(self):
        """The page comes from the folder under test. Without a browser nothing is claimed."""
        site = folder(self)
        write(site / "index.html", "home")

        def inspect(_cdp, origin, route, _axe):
            """Read the page as the browser would."""
            with urllib.request.urlopen(origin + route, timeout=5) as reply:
                return reply.read()

        with (
            mock.patch.object(browser_audit, "find_browser", return_value="/chrome"),
            mock.patch.object(browser_audit, "inspect_route", inspect),
            mock.patch.object(browser_audit, "headless_page", lambda _browser: contextlib.nullcontext()),
        ):
            self.assertEqual(browser_audit.run_browser_checks(site, ["/"]), {"/": b"home"})
        with mock.patch.object(browser_audit, "find_browser", return_value=None):
            self.assertEqual(browser_audit.run_browser_checks(site, ["/"]), {})


if __name__ == "__main__":
    unittest.main()
