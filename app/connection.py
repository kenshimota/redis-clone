import asyncio


from app.redis_error import RedisError
from app.extract_commands import ExtractCommands
from app.commands import redis_get, redis_echo, redis_command, redis_lpop, redis_ping
from app.commands import redis_set, redis_ppush, redis_lrange, redis_lpush, redis_llen

COMMANDS = {
    "PING":  redis_ping.RedisPing,
    "GET": redis_get.RedisGet,
    "SET": redis_set.RedisSet,
    "ECHO": redis_echo.RedisEcho,
    "RPUSH": redis_ppush.RedisPPush,
    "LRANGE": redis_lrange.RedisLRange,
    "LPUSH": redis_lpush.RedisLPush,
    "LLEN": redis_llen.RedisLLen,
    "LPOP": redis_lpop.RedisLPop,
}


async def handle_command(s: str, writer: asyncio.StreamWriter) -> None:
    s = s.strip()
    cmd, *args = s.split(' ')
    cmd = f"{cmd}".upper()

    if not COMMANDS[cmd]:
        raise RedisError(writer, "command not found")

    obj: redis_command.RedisCommand = COMMANDS[cmd]()
    obj.execute(writer, args)
    await writer.drain()


async def handle_client(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    """function that handle connection for client
    Args:
        reader(asyncio.StreamReader): allow us to get buffer by stream.
        writer(asyncio.StreamWriter): allow us to send or write a message to client did a request.
    Returns:
        None
    """
    extractor = ExtractCommands()

    try:
        while True:
            data: bytes = await reader.read(1024)
            if not data:
                break

            extractor.append(data)

            while not extractor.is_empty():
                command = extractor.next()
                await handle_command(command, writer=writer)

    finally:
        writer.close()
        await writer.wait_closed()
