from abc import ABC, abstractmethod
from asyncio import StreamWriter
from typing import List


class RedisCommand(ABC):
    @abstractmethod
    def execute(self, writer: StreamWriter, args: List[str]) -> None:
        """execute end response to write"""
        pass
