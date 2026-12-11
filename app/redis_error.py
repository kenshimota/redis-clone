from asyncio import StreamWriter

from app.redis_output import RedisOutput


class RedisError(Exception):

    """Reply the server sent as a RESP error (`-ERR ...`)."""
    def __init__(writer: StreamWriter, message: str) -> None:
        out = RedisOutput()
        writer.write(out.error(message))
        super.__init__(message)
