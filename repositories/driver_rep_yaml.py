from repositories.driver_repository import DriverRepository
from storage.yaml_storage import YamlStorage


class Driver_rep_yaml:
    def __init__(self, file_path):
        self.__repository = DriverRepository(YamlStorage(file_path))

    def read_all(self):
        self.__repository.read_all()

    def write_all(self):
        self.__repository.write_all()

    def get_by_id(self, driver_id):
        return self.__repository.get_by_id(driver_id)

    def get_k_n_short_list(self, k, n, *, min_experience=None, sort_by=None):
        return self.__repository.get_k_n_short_list(
            k, n, min_experience=min_experience, sort_by=sort_by
        )

    def sort_by_last_name(self):
        self.__repository.sort_by_last_name()

    def add(self, driver):
        return self.__repository.add(driver)

    def replace(self, driver_id, driver):
        self.__repository.replace(driver_id, driver)

    def delete(self, driver_id):
        self.__repository.delete(driver_id)

    def get_count(self, *, min_experience=None):
        return self.__repository.get_count(min_experience=min_experience)
