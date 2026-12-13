from typing import List
from asyncio import StreamWriter
from datetime import datetime, timedelta

from app.redis_data import RedisData
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand


class RedisPPush(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        out = RedisOutput()
        key, *vals = args

        arr = RedisData().get_data(key)

        if not arr:
            arr = []

        for val in vals:
            arr.append(val)

        RedisData().set_data(key, arr)
        writer.write(out.integer(len(arr)))
