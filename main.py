from pathlib import Path
from tempfile import TemporaryDirectory

from driver import Driver
from driver_rep_yaml import Driver_rep_yaml


with TemporaryDirectory() as directory:
    path = Path(directory) / "drivers.yaml"
    repository = Driver_rep_yaml(path)
    repository.read_all()
    assert repository.get_count() == 0

    petrov_id = repository.add(Driver("Петров;Пётр;;10"))
    ivanov_id = repository.add(Driver("Иванов;Иван;Иванович;5"))
    assert petrov_id != ivanov_id
    assert repository.get_by_id(petrov_id).last_name == "Петров"

    repository.sort_by_last_name()
    assert repository.get_k_n_short_list(1, 1)[0].last_name == "Иванов"
    assert repository.get_k_n_short_list(2, 1)[0].last_name == "Петров"
    assert repository.get_k_n_short_list(3, 1) == []

    replacement = Driver("Сидоров;Сергей;;7")
    repository.replace(petrov_id, replacement)
    assert repository.get_by_id(petrov_id) == replacement

    repository.delete(ivanov_id)
    assert repository.get_count() == 1
    repository.write_all()

    loaded = Driver_rep_yaml(path)
    loaded.read_all()
    assert loaded.get_count() == 1
    assert loaded.get_by_id(petrov_id) == replacement

print("Все проверки YAML-репозитория прошли")