from typing import Optional, List
from datetime import datetime


class SingletonMeta(type):
    """
    The Singleton class can be implemented in different ways in Python. Some
    possible methods include: base class, decorator, metaclass. We will use the
    metaclass because it is best suited for this purpose.
    """

    _instances = {}

    def __call__(cls, *args, **kwargs):
        """
        Possible changes to the value of the `__init__` argument do not affect
        the returned instance.
        """
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class RedisData(metaclass=SingletonMeta):

    def __init__(self):
        self.data = {}
        self.exp = {}

    def set_data(self, key: str, value: str | List[str], exp: Optional[datetime] = None) -> None:
        self.data[key] = value
        self.exp[key] = exp

    def get_data(self, key: str) -> Optional[str | List[str]]:
        print(f"fetching data key: {key}")
        if key not in self.data:
            return None

        now = datetime.now()
        if self.exp.get(key) and now >= self.exp[key]:
            self.exp.pop(key)
            self.data.pop(key)
            return None

        return self.data[key]
