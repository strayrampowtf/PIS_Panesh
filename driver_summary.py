class DriverSummary:
    def __init__(self, driver):
        self.__last_name = driver.last_name
        self.__first_initial = driver.first_name[0]

        if driver.patronymic is None:
            self.__patronymic_initial = None
        else:
            self.__patronymic_initial = driver.patronymic[0]

    @property
    def last_name(self):
        return self.__last_name

    @property
    def first_initial(self):
        return self.__first_initial

    @property
    def patronymic_initial(self):
        return self.__patronymic_initial

    def __str__(self):
        initials = f"{self.first_initial}."

        if self.patronymic_initial is not None:
            initials = f"{initials}{self.patronymic_initial}."

        return f"{self.last_name} {initials}"