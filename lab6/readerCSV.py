import csv
from typing import Any
from lab6.abc_methods import Reader


class CSVreader(Reader):
    def __init__(self, file_path: str) -> None:
        self.file_path = file_path

    def read_data(self) -> list[dict[str, Any]]:
        raw_data: list[dict[str, Any]] = []

        with open(self.file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                raw_data.append(row)

        return raw_data