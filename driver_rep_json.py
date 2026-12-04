from driver_repository import DriverRepository
from json_storage import JsonStorage


class Driver_rep_json:
    def __init__(self, file_path):
        self.__repository = DriverRepository(JsonStorage(file_path))

    def read_all(self):
        self.__repository.read_all()

    def write_all(self):
        self.__repository.write_all()


    def get_by_id(self, driver_id):
        return self.__repository.get_by_id(driver_id)

    def get_k_n_short_list(self, k, n):
        return self.__repository.get_k_n_short_list(k, n)

    def sort_by_last_name(self):
        self.__repository.sort_by_last_name()

    def add(self, driver):
        return self.__repository.add(driver)

    def replace(self, driver_id, driver):
        self.__repository.replace(driver_id, driver)

    def delete(self, driver_id):
        self.__repository.delete(driver_id)

    def get_count(self):
        return self.__repository.get_count()