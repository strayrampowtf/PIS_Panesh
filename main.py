from pathlib import Path
from tempfile import TemporaryDirectory

from driver import Driver
from driver_rep_json import Driver_rep_json
from driver_rep_yaml import Driver_rep_yaml


def show_page(repository, page, size):
    drivers = repository.get_k_n_short_list(page, size)
    return ", ".join(str(driver) for driver in drivers) or "пусто"


def demonstrate(repository_class, path):
    repository = repository_class(path)
    repository.read_all()
    print(f"\n{path.suffix[1:].upper()}")
    print("Записей при открытии:", repository.get_count())

    petrov_id = repository.add(Driver("Петров;Пётр;;10"))
    ivanov_id = repository.add(Driver("Иванов;Иван;Иванович;5"))
    repository.add(Driver("Сидоров;Сергей;;7"))
    print("После добавления:", show_page(repository, 1, 3))
    print(f"Поиск по ID {petrov_id}:", repository.get_by_id(petrov_id))

    repository.sort_by_last_name()
    print("После сортировки, страница 1:", show_page(repository, 1, 2))
    print("После сортировки, страница 2:", show_page(repository, 2, 2))

    repository.replace(petrov_id, Driver("Смирнов;Алексей;;12"))
    print(f"После замены, ID {petrov_id}:", repository.get_by_id(petrov_id))
    print(f"Удаляем ID {ivanov_id}:", repository.get_by_id(ivanov_id).last_name)
    repository.delete(ivanov_id)
    repository.write_all()

    loaded = repository_class(path)
    loaded.read_all()
    print("После записи и повторного чтения:", show_page(loaded, 1, 3))
    print("Записей в файле:", loaded.get_count())


def main():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        demonstrate(Driver_rep_json, root / "drivers.json")
        demonstrate(Driver_rep_yaml, root / "drivers.yaml")


if __name__ == "__main__":
    main()
