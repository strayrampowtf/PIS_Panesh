class DriverDbAdapter:
    def __init__(self, repository):
        self.__repository = repository

    def read(self):
        return self.__repository.fetch_records()

    def write(self, records):
        self.__repository.insert_records(records)

    def get_by_id(self, driver_id):
        return self.__repository.get_by_id(driver_id)

    def get_k_n_short_list(self, k, n):
        return self.__repository.get_k_n_short_list(k, n)

    def add(self, driver):
        return self.__repository.add(driver)

    def replace(self, driver_id, driver):
        self.__repository.replace(driver_id, driver)

    def delete(self, driver_id):
        self.__repository.delete(driver_id)

    def get_count(self):
        return self.__repository.get_count()
