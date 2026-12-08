"""Shared pytest fixtures: a real server on a free port plus one client."""

from collections.abc import Iterator

import pytest

from tests.support import Connection, ServerHarness


@pytest.fixture
def server() -> Iterator[ServerHarness]:
    with ServerHarness() as harness:
        yield harness


@pytest.fixture
def conn(server: ServerHarness) -> Iterator[Connection]:
    with server.connect() as connection:
        yield connection
