from typing import List
from asyncio import StreamWriter
from datetime import datetime, timedelta

from app.redis_data import RedisData
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand


class RedisSet(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        out = RedisOutput()
        exp = None
        key, val, *rest = args

        if rest:
            rest[0] = rest[0].upper()
            rest[1] = int(rest[1])
            if rest[0] == "EX":
                rest[1] = rest[1] * 1000
            exp = datetime.now() + timedelta(milliseconds=int(rest[1]))

        RedisData().set_data(key, val, exp)
        writer.write(out.simple("OK"))
