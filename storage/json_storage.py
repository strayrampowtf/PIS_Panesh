import json
from pathlib import Path


class JsonStorage:
    def __init__(self, file_path):
        self.__file_path = Path(file_path)  # создаю обьект пути к файлу

    def read(self):
        if not self.__file_path.exists():
            return []

        with self.__file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("JSON-файл должен содержать список записей")

        return data

    def write(self, data):
        with self.__file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
