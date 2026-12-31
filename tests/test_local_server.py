"""The web server that the browser tests use."""

from __future__ import annotations

import socket
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import devtools


class TestLocalServer(unittest.TestCase):
    """A busy computer must not make a page look broken."""

    def test_many_connections_can_wait_for_the_test_server(self) -> None:
        """With the usual five places, the browser was turned away and a search found nothing."""
        with tempfile.TemporaryDirectory() as folder, devtools.serve(Path(folder)) as origin:
            host, port = origin.removeprefix("http://").split(":")
            waiting = [socket.create_connection((host, int(port)), timeout=5) for _ in range(100)]
            for one in waiting:
                one.close()
        self.assertGreaterEqual(devtools.LocalServer.request_queue_size, 128)


if __name__ == "__main__":
    unittest.main()
