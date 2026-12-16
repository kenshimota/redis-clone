from typing import Optional, List

ENCODE = "utf-8"


class RedisOutput:

    def simple(self, s: str) -> bytes:
        return f"+{s.strip()}\r\n".encode(ENCODE)

    def integer(self, num: int) -> bytes:
        return f":{num}\r\n".encode(ENCODE)

    def error(self, s: str) -> bytes:
        return f"-ERR {s}\r\n".encode(ENCODE)

    def array(self, s: Optional[str|List[str]] = []) -> bytes:
        if not s or len(s) == 0:
            return "*0\r\n".encode(ENCODE)

        out = f"*{len(s)}\r\n"
        out += self._bulk(s)
        return out.encode(ENCODE)

    def bulk(self, s: Optional[str|List[str]] = []) -> bytes:
        if not s:
            return "$-1\r\n".encode(ENCODE)
        return self._bulk(s).encode(ENCODE)

    def _bulk(self, s: Optional[str|List[str]] = []) -> str:
        output = ""

        for current in s:
            current = current.strip()
            length = len(current)
            output += f"${length}\r\n{current}\r\n"
        
        return output
