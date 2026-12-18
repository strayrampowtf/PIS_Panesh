class DriverDbQueryDecorator:
    def __init__(self, repository, *, min_experience=None, sort_by="id"):
        self.__repository = repository
        self.__min_experience = min_experience
        self.__sort_by = sort_by

    def get_k_n_short_list(self, k, n):
        return self.__repository.get_k_n_short_list(
            k,
            n,
            min_experience=self.__min_experience,
            sort_by=self.__sort_by,
        )

    def get_count(self):
        return self.__repository.get_count(
            min_experience=self.__min_experience,
        )

    def get_by_id(self, driver_id):
        return self.__repository.get_by_id(driver_id)

    def add(self, driver):
        return self.__repository.add(driver)

    def replace(self, driver_id, driver):
        self.__repository.replace(driver_id, driver)

    def delete(self, driver_id):
        self.__repository.delete(driver_id)