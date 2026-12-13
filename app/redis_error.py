from asyncio import StreamWriter

from app.redis_output import RedisOutput


class RedisError(Exception):

    """Reply the server sent as a RESP error (`-ERR ...`)."""

    def __init__(self, writer: StreamWriter, message: str) -> None:
        out = RedisOutput()
        writer.write(out.error(message))
        writer.drain()
        super.__init__(message)
