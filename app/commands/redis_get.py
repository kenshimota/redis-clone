from typing import List
from asyncio import StreamWriter

from app.redis_error import RedisError
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand
from app.redis_data import RedisData


class RedisGet(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        if not args:
            raise RedisError(writer, "faltan arguments")

        out = RedisOutput()
        data = RedisData().get_data(args[0])
        if not data:
            writer.write(out.bulk([]))
            return

        writer.write(out.bulk([data]))
