from typing import List
from asyncio import StreamWriter

from app.redis_error import RedisError
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand


class RedisEcho(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        if not args:
            raise RedisError(writer, "faltan arguments")

        out = RedisOutput()
        print("entro en echo")
        print(out.bulk(args))
        writer.write(out.bulk(args))
