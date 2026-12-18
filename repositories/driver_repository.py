from domain.driver import Driver
from domain.driver_mapper import DriverMapper


class DriverRepository:
    def __init__(self, storage=None):
        self.__storage = storage
        self.__drivers = {}

    def __resolve_storage(self, storage):
        if storage is None:
            storage = self.__storage
        if storage is None:
            raise ValueError("Укажите хранилище")
        return storage

    def read_all(self, source=None):
        source = self.__resolve_storage(source)
        drivers = {}

        for record in source.read():
            if not isinstance(record, dict) or set(record) != {"id", "driver"}:
                raise ValueError("Запись должна содержать поля id и driver")

            driver_id = record["id"]
            self.__validate_id(driver_id)

            if driver_id in drivers:
                raise ValueError(f"ID {driver_id} повторяется")

            drivers[driver_id] = Driver(record["driver"])

        self.__drivers = drivers

    def write_all(self, destination=None, *, ids=None):
        destination = self.__resolve_storage(destination)
        if ids is None:
            ids = self.__drivers
        records = []
        seen = set()
        for driver_id in ids:
            driver = self.get_by_id(driver_id)
            if driver_id in seen:
                raise ValueError(f"ID {driver_id} повторяется")
            seen.add(driver_id)
            records.append({"id": driver_id, "driver": DriverMapper.to_dict(driver)})
        destination.write(records)

    def get_all(self):
        return self.__drivers.copy()

    def get_by_id(self, driver_id):
        self.__validate_id(driver_id)

        if driver_id not in self.__drivers:
            raise KeyError(f"Водитель с ID {driver_id} не найден")

        return self.__drivers[driver_id]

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

    def get_count(self, *, min_experience=None):
        return len(self.__select_drivers(min_experience))

    def get_k_n_short_list(self, k, n, *, min_experience=None, sort_by=None):
        if type(k) is not int or k <= 0:
            raise ValueError("Номер страницы должен быть положительным целым числом")

        if type(n) is not int or n <= 0:
            raise ValueError("Размер страницы должен быть положительным целым числом")

        if sort_by not in (None, "id", "last_name"):
            raise ValueError("Доступна сортировка по id или last_name")

        records = self.__select_drivers(min_experience)

        if sort_by == "id":
            records.sort(key=lambda item: item[0])
        elif sort_by == "last_name":
            records.sort(key=lambda item: (item[1].last_name.casefold(), item[0]))

        start = (k - 1) * n
        return [
            DriverMapper.to_summary(driver) for _, driver in records[start : start + n]
        ]

    def __select_drivers(self, min_experience):
        records = list(self.__drivers.items())

        if min_experience is None:
            return records

        Driver.validate_experience(min_experience)
        return [
            (driver_id, driver)
            for driver_id, driver in records
            if driver.experience_years >= min_experience
        ]

    @staticmethod
    def __validate_id(driver_id):
        if type(driver_id) is not int or driver_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

    @staticmethod
    def __validate_driver(driver):
        if not isinstance(driver, Driver):
            raise TypeError("Необходимо передать объект Driver")
