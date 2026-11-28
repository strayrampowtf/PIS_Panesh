from driver import Driver
from driver_mapper import DriverMapper
from yaml_storage import YamlStorage


class Driver_rep_yaml:
    def __init__(self, file_path):
        self.__storage = YamlStorage(file_path)
        self.__drivers = {}

    def read_all(self):
        drivers = {}

        for record in self.__storage.read():
            if not isinstance(record, dict) or set(record) != {"id", "driver"}:
                raise ValueError("Запись должна содержать поля id и driver")

            driver_id = record["id"]
            self.__validate_id(driver_id)

            if driver_id in drivers:
                raise ValueError(f"ID {driver_id} повторяется")

            drivers[driver_id] = Driver(record["driver"])

        self.__drivers = drivers

    def write_all(self):
        records = [
            {"id": driver_id, "driver": DriverMapper.to_dict(driver)}
            for driver_id, driver in self.__drivers.items()
        ]
        self.__storage.write(records)

    def get_by_id(self, driver_id):
        self.__validate_id(driver_id)

        if driver_id not in self.__drivers:
            raise KeyError(f"Водитель с ID {driver_id} не найден")

        return self.__drivers[driver_id]

    def get_k_n_short_list(self, k, n):
        if type(k) is not int or k <= 0:
            raise ValueError("Номер страницы должен быть положительным целым числом")

        if type(n) is not int or n <= 0:
            raise ValueError("Размер страницы должен быть положительным целым числом")

        start = (k - 1) * n
        drivers = list(self.__drivers.values())[start:start + n]
        return [DriverMapper.to_summary(driver) for driver in drivers]

    def sort_by_last_name(self):
        sorted_items = sorted(
            self.__drivers.items(),
            key=lambda item: item[1].last_name.casefold(),
        )
        self.__drivers = dict(sorted_items)

    def add(self, driver):
        self.__validate_driver(driver)

        driver_id = max(self.__drivers, default=0) + 1
        self.__drivers[driver_id] = driver
        return driver_id

    def replace(self, driver_id, driver):
        self.get_by_id(driver_id)
        self.__validate_driver(driver)
        self.__drivers[driver_id] = driver

    def delete(self, driver_id):
        self.get_by_id(driver_id)
        del self.__drivers[driver_id]

    def get_count(self):
        return len(self.__drivers)

    @staticmethod
    def __validate_id(driver_id):
        if type(driver_id) is not int or driver_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

    @staticmethod
    def __validate_driver(driver):
        if not isinstance(driver, Driver):
            raise TypeError("Необходимо передать объект Driver")