class DriverDetailsModel:
    def __init__(self, repository):
        self.__repository = repository
        self.__observers = []

    def subscribe(self, observer):
        if observer not in self.__observers:
            self.__observers.append(observer)

    def unsubscribe(self, observer):
        self.__observers.remove(observer)

    def load(self, driver_id):
        self.__repository.read_all()
        driver = self.__repository.get_by_id(driver_id)
        self.__notify(driver_id, driver)

    def __notify(self, driver_id, driver):
        for observer in self.__observers.copy():
            observer.update(driver_id, driver)
