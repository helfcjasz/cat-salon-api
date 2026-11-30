from abc import ABC, abstractmethod
from typing import Any

class Reader(ABC):
    @abstractmethod
    def read_data(self) -> list[dict[str, Any]]:
        pass

class Writer(ABC):
    @abstractmethod
    def write_data(self, data: list[dict[str, Any]]) -> None:
        pass