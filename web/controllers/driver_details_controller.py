class DriverDetailsController:
    def __init__(self, model, view):
        self.__model = model
        self.__view = view
        self.__page = None

    def show(self, driver_id):
        self.__page = None
        self.__model.subscribe(self)
        try:
            self.__model.load(driver_id)
        finally:
            self.__model.unsubscribe(self)

        if self.__page is None:
            raise RuntimeError("Карточка водителя не сформирована")
        return self.__page

    def update(self, driver_id, driver):
        self.__page = self.__view.render(
            driver_id,
            driver.last_name,
            driver.first_name,
            driver.patronymic or "Не указано",
            driver.experience_years,
        )
