import json
from typing import Any
from lab6.abc_methods import Writer


class JSONWriter(Writer):
    def __init__(self, file_path: str) -> None:
        self.file_path = file_path

    def write_data(self, data: list[dict[str, Any]]) -> None:
        with open(self.file_path, mode="w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4, default=str)