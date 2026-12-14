"""Tests for the RPUSH / LRANGE (list) stages."""

import pytest

from tests.support import Connection, RedisError


@pytest.fixture
def key(request: pytest.FixtureRequest) -> str:
    """A fresh key per test, so a process-global store cannot leak state."""
    return f"list:{request.node.name}"


def rpush(conn: Connection, key: str, *values: str) -> int:
    """Send RPUSH and return the resulting list length."""
    conn.send("RPUSH", key, *values)
    return conn.read()


def populate(conn: Connection, key: str) -> None:
    """Create the list [a, b, c, d, e]."""
    assert rpush(conn, key, "a", "b", "c", "d", "e") == 5


def test_rpush_returns_length_after_push(conn: Connection, key: str) -> None:
    assert rpush(conn, key, "a") == 1


def test_rpush_creates_missing_key(conn: Connection, key: str) -> None:
    conn.send("LRANGE", key, "0", "-1")
    assert conn.read() == []

    assert rpush(conn, key, "a") == 1

    conn.send("LRANGE", key, "0", "-1")
    assert conn.read() == [b"a"]


def test_rpush_multiple_values_return_total_length(
    conn: Connection, key: str
) -> None:
    assert rpush(conn, key, "a", "b", "c") == 3


def test_rpush_successive_pushes_append_to_the_end(
    conn: Connection, key: str
) -> None:
    assert rpush(conn, key, "a") == 1
    assert rpush(conn, key, "b") == 2
    assert rpush(conn, key, "c", "d") == 4

    conn.send("LRANGE", key, "0", "-1")
    assert conn.read() == [b"a", b"b", b"c", b"d"]


def test_rpush_on_non_list_key_returns_wrongtype(
    conn: Connection, key: str
) -> None:
    conn.send("SET", key, "not-a-list")
    assert conn.read() == "OK"

    conn.send("RPUSH", key, "a")
    with pytest.raises(RedisError, match="WRONGTYPE"):
        conn.read()


@pytest.mark.parametrize(
    ("start", "stop", "expected"),
    [
        ("0", "1", [b"a", b"b"]),
        ("1", "3", [b"b", b"c", b"d"]),
        ("-2", "-1", [b"d", b"e"]),
        ("-100", "2", [b"a", b"b", b"c"]),
        ("-5", "-1", [b"a", b"b", b"c", b"d", b"e"]),
        ("-6", "-1", [b"a", b"b", b"c", b"d", b"e"]),
        ("-10", "-1", [b"a", b"b", b"c", b"d", b"e"]),
        ("-6", "0", [b"a"]),
        ("-10", "-8", []),
        ("1", "100", [b"b", b"c", b"d", b"e"]),
        ("0", "-1", [b"a", b"b", b"c", b"d", b"e"]),
        ("3", "1", []),
        ("10", "20", []),
        ("-1", "-2", []),
    ],
)
def test_lrange_index_handling(
    conn: Connection, key: str, start: str, stop: str, expected: list[bytes]
) -> None:
    populate(conn, key)
    conn.send("LRANGE", key, start, stop)
    assert conn.read() == expected


def test_lrange_missing_key_returns_empty_array(
    conn: Connection, key: str
) -> None:
    conn.send("LRANGE", key, "0", "-1")
    assert conn.read() == []


def test_lrange_on_non_list_key_returns_wrongtype(
    conn: Connection, key: str
) -> None:
    conn.send("SET", key, "not-a-list")
    assert conn.read() == "OK"

    conn.send("LRANGE", key, "0", "-1")
    with pytest.raises(RedisError, match="WRONGTYPE"):
        conn.read()
