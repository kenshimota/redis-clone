from typing import List
from asyncio import StreamWriter
from datetime import datetime, timedelta

from app.redis_data import RedisData
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand
from app.redis_error import RedisError


class RedisLPop(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        count: int = 1
        out = RedisOutput()
        key, *vals = args

        arr = RedisData().get_data(key)
        if not arr:
            arr = []

        if type(arr) != list:
            raise RedisError(writer, "WRONGTYPE")

        if len(arr) == 0:
            writer.write(out.bulk())
            return

        if vals and vals[0].isdigit():
            count = int(vals[0])

        res: List[str] = []
        while count > 0:
            val = arr.pop(0)
            res.append(val)
            count -= 1

        data = out.array(res) if len(res) > 1 else out.bulk(res)
        writer.write(data)
