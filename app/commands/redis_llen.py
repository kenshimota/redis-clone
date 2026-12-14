from typing import List
from asyncio import StreamWriter

from app.redis_error import RedisError
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand
from app.redis_data import RedisData


class RedisLLen(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        if not args:
            raise RedisError(writer, "faltan arguments")

        key, *_ = args
        out = RedisOutput()
        arr = RedisData().get_data(key)

        if type(arr) != list:
            writer.write(out.integer(0))
            return


        writer.write(out.integer(len(arr)))

