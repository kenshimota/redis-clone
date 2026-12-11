from typing import List
from asyncio import StreamWriter

from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand


class RedisPing(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        out = RedisOutput()
        writer.write(out.simple("PONG"))
