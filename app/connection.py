import asyncio
from app import extract_commands
from app.extract_commands import ExtractCommands


DATA = {}


async def handle_command(s: str, writer: asyncio.StreamWriter) -> None:
    s = s.strip()
    cmd, *args = s.split(' ')
    cmd = f"{cmd}".upper()

    if cmd == "PING":
        writer.write(b"+PONG\r\n")
    elif cmd == "ECHO":
        joined = " ".join(args)
        joined.strip()
        joined = "\r\n".join([f'${len(joined)}', f"{joined}\r\n"])
        writer.write(joined.encode("utf-8"))
    elif cmd == "SET":
        key, val = args
        DATA[key] = val.strip()
        writer.write("+OK\r\n".encode("utf-8"))
    elif cmd == "GET":
        key = args[0]
        if not key in DATA:
           writer.write("$-1\r\n".encode("utf-8"))
        else:
            msg = DATA[key]
            writer.write(f"${len(msg)}\r\n{msg}\r\n".encode("utf-8"))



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

