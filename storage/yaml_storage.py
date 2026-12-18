from pathlib import Path

import yaml


class YamlStorage:
    def __init__(self, file_path):
        self.__file_path = Path(file_path)

    def read(self):
        if not self.__file_path.exists():
            return []

        with self.__file_path.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file)

        if not isinstance(data, list):
            raise ValueError("YAML-файл должен содержать список записей")

        return data

    def write(self, data):
        with self.__file_path.open("w", encoding="utf-8") as file:
            yaml.safe_dump(
                data,
                file,
                allow_unicode=True,
                sort_keys=False,
            )
