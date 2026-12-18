from pathlib import Path
from tempfile import TemporaryDirectory

from domain.driver import Driver
from repositories.driver_repository import DriverRepository
from storage.json_storage import JsonStorage
from storage.yaml_storage import YamlStorage


class MemoryStorage:
    def __init__(self):
        self.records = []

    def read(self):
        return self.records

    def write(self, records):
        self.records = records


def test_transfer():
    with TemporaryDirectory() as directory:
        source = JsonStorage(Path(directory) / "in.json")
        target = YamlStorage(Path(directory) / "out.yaml")
        repository = DriverRepository(source)
        repository.add(Driver("Иванов;Иван;;5"))
        second = repository.add(Driver("Петров;Пётр;Иванович;10"))
        repository.write_all()
        repository.read_all(source)
        original = repository.get_all()
        repository.write_all(target, ids=[second])
        assert repository.get_all() == original
        repository.read_all(target)
        assert repository.get_all() == {second: original[second]}
        memory = MemoryStorage()
        repository.write_all(memory)
        repository.read_all(memory)
        assert repository.get_all() == {second: original[second]}
        repository.read_all()
        assert repository.get_all() == original


if __name__ == "__main__":
    test_transfer()
    print("OK")
