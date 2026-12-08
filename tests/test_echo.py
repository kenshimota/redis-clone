"""Tests for the "respond to ECHO" stage (RESP bulk-string echo)."""

import pytest

from tests.support import Connection, RedisError, encode


def encode_many(*commands: tuple[str, str]) -> bytes:
    """Concatenate several commands into one RESP byte string."""
    return b"".join(encode(*command) for command in commands)


def test_echo_returns_the_argument_as_bulk_string(conn: Connection) -> None:
    conn.send("ECHO", "hola")
    assert conn.read() == b"hola"


def test_echo_empty_string_returns_empty_bulk_string(conn: Connection) -> None:
    conn.send("ECHO", "")
    assert conn.read() == b""


def test_echo_preserves_spaces_inside_the_value(conn: Connection) -> None:
    conn.send("ECHO", "hello world")
    assert conn.read() == b"hello world"


@pytest.mark.parametrize("spelling", ["echo", "EcHo"])
def test_echo_command_name_is_case_insensitive(
    conn: Connection, spelling: str
) -> None:
    conn.send(spelling, "valor")
    assert conn.read() == b"valor"


def test_echo_with_extra_arguments_returns_an_error(conn: Connection) -> None:
    # Real Redis rejects wrong arity: "ERR wrong number of arguments
    # for 'echo' command". CodeCrafters only sends one argument, but a
    # second one must not be silently ignored or concatenated.
    conn.send("ECHO", "uno", "dos")
    with pytest.raises(RedisError):
        conn.read()


def test_echo_without_argument_returns_an_error(conn: Connection) -> None:
    conn.send("ECHO")
    with pytest.raises(RedisError):
        conn.read()


def test_ping_and_echo_share_a_connection_without_losing_replies(
    conn: Connection,
) -> None:
    conn.send("PING")
    assert conn.read() == "PONG"
    conn.send("ECHO", "hola")
    assert conn.read() == b"hola"
    conn.send("ECHO", "adios")
    assert conn.read() == b"adios"
    conn.send("PING")
    assert conn.read() == "PONG"


def test_two_echo_commands_in_one_packet(conn: Connection) -> None:
    conn.send_raw(encode_many(("ECHO", "uno"), ("ECHO", "dos")))
    assert conn.read() == b"uno"
    assert conn.read() == b"dos"


def test_echo_split_across_two_sends(conn: Connection) -> None:
    value = b"partido"
    command = encode("ECHO", value.decode())
    # Split inside the bulk payload, so no reply can be built
    # until the rest of the command arrives.
    cut = command.index(value) + 3
    conn.send_raw(command[:cut])
    conn.send_raw(command[cut:])
    assert conn.read() == value
