from typing import Optional

ENCODE = "utf-8"


class RedisOutput:

    def simple(self, s: str) -> bytes:
        return f"+{s.strip()}\r\n".encode(ENCODE)

    def integer(self, num: int) -> bytes:
        return f":{num}\r\n".encode(ENCODE)

    def error(self, s: str) -> bytes:
        return f"-ERR {s}\r\n".encode(ENCODE)

    def bulk(self, s: Optional[str] = []) -> bytes:
        if not s:
            return "$-1\r\n".encode(ENCODE)

        output = ""
        for current in s:
            current = current.strip()
            length = len(current)
            output += f"${length}\r\n{current}\r\n"

        return output.encode(ENCODE)
