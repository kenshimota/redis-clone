from typing import Optional

ENCODE = "utf-8"


class RedisOutput:

    def simple(self, s: str) -> bytes:
        return f"+{s.strip()}\r\n".encode(ENCODE)

    def error(self, s: str) -> bytes:
        return f"-ERR {s}\r\n".encode(ENCODE)

    def bulk(self, s: Optional[str]) -> bytes:
        if s is None:
            return f"$-1\r\n".encode(ENCODE)

        s = s.strip()
        length = len(s)
        return f"${length}\r\n{s}\r\n".encode(ENCODE)
