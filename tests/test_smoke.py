"""Smoke test for the test harness itself (stage: respond to PING)."""

from tests.support import Connection


def test_ping_replies_pong(conn: Connection) -> None:
    conn.send("PING")
    assert conn.read() == "PONG"
