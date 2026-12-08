from typing import List
from collections import deque

class ExtractCommands:
    def __init__(self) -> None:
        self.buffer = []
        self.commands = deque()

    def append(self, buffer: bytes) -> None:
        i: int = 0
        argc: int = 0
        length: int = 0
        commands: List[str] = []
        f: set[str] = set(['\n', '\r'])
        s = buffer.decode('utf-8')


        while i < len(s):
            if s[i] in f:
                i += 1
                continue

            if s[i] == '*':
                i += 1
                argc = 0

                while s[i].isdigit():
                    argc = (argc * 10) + int(s[i])
                    i += 1
                commands.append('')
                continue

            if s[i] == '$':
                i += 1
                length = 0

                while s[i].isdigit():
                    length = (length * 10) + int(s[i])
                    i += 1

                commands[-1] = f"{commands[-1]} {s[i+2: i+2+length]}"
                i += length + 2
                continue

        for c in commands:
            self.commands.append(c)

    def next(self) -> str:
        return self.commands.popleft() if not self.is_empty() else ''

    def is_empty(self) -> bool:
        return len(self.commands) == 0




