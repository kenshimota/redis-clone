from typing import List
from asyncio import StreamWriter
from datetime import datetime, timedelta

from app.redis_data import RedisData
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand
from app.redis_error import RedisError


class RedisLPush(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        out = RedisOutput()
        key, *vals = args

        arr = RedisData().get_data(key)

        if not arr:
            arr = []

        if type(arr) != list:
            raise RedisError(writer, "WRONGTYPE")

        res: List[str] = []
        for i in range(len(vals) - 1, -1, -1):
            res.append(vals[i])

        for val in arr:
            res.append(val)

        RedisData().set_data(key, res)
        writer.write(out.integer(len(res)))
