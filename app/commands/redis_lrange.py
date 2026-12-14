from typing import List
from asyncio import StreamWriter

from app.redis_error import RedisError
from app.redis_output import RedisOutput
from app.commands.redis_command import RedisCommand
from app.redis_data import RedisData


class RedisLRange(RedisCommand):

    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        if not args:
            raise RedisError(writer, "faltan arguments")

        key, i, j = args
        i = int(i)
        j = int(j)

        out = RedisOutput()
        data = RedisData().get_data(key)
        response = []

        if not data:
            writer.write(out.array([]))
            return

        if type(data) != list:
            raise RedisError(writer, "WRONGTYPE")

        n: int = len(data)

        if i < 0:
            i = n + i

        if j < 0:
            j = n + j

        if n <= j:
            j = n - 1

        if i < 0:
            i = 0
        if j < 0:
            j = -1

        for index in range(i, j + 1):
            response.append(data[index])

        print(response)
        writer.write(out.array(response))
