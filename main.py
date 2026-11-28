from driver import Driver
from driver_rep_json import Driver_rep_json


repository = Driver_rep_json("drivers_test.json")

petrov_id = repository.add(Driver("Петров;Пётр;;10"))
repository.add(Driver("Иванов;Иван;Иванович;5"))
repository.add(Driver("Сидоров;Сергей;;7"))

repository.sort_by_last_name()

assert [item.last_name for item in repository.get_k_n_short_list(1, 2)] == [
    "Иванов",
    "Петров",
]
assert [item.last_name for item in repository.get_k_n_short_list(2, 2)] == [
    "Сидоров",
]
assert repository.get_k_n_short_list(3, 2) == []
assert repository.get_by_id(petrov_id).last_name == "Петров"

print("Сортировка и страницы работают")