class DriverListController:
    def __init__(self, repository, view):
        self.__repository = repository
        self.__view = view

    def show_list(self):
        self.__repository.read_all()
        drivers = self.__repository.get_all()
        rows = [
            (driver_id, driver.to_short_string())
            for driver_id, driver in drivers.items()
        ]
        return self.__view.render(rows)
