class Driver:
    def __init__(self, last_name, first_name, patronymic, experience_years):
        Driver.validate_last_name(last_name)
        Driver.validate_first_name(first_name)
        Driver.validate_patronymic(patronymic)
        Driver.validate_experience(experience_years)

        self.__last_name = last_name
        self.__first_name = first_name
        self.__patronymic = patronymic
        self.__experience_years = experience_years
    @property
    def last_name(self):
        return self.__last_name

    @property
    def first_name(self):
        return self.__first_name

    @property
    def patronymic(self):
        return self.__patronymic

    @property
    def experience_years(self):
        return self.__experience_years

    @staticmethod
    def validate_experience(experience_years):
        if type(experience_years) is not int:
            raise TypeError("Стаж должен быть целым числом")

        if experience_years < 0:
            raise ValueError("Стаж не может быть отрицательным")

    @staticmethod
    def validate_last_name(last_name):
        Driver._validate_required_string(last_name, "Фамилия")

    @staticmethod
    def validate_first_name(first_name):
        Driver._validate_required_string(first_name, "Имя")

    @staticmethod
    def validate_patronymic(patronymic):
        if patronymic is None:
            return

        Driver._validate_required_string(patronymic, "Отчество")

    @staticmethod
    def _validate_required_string(value, field_name):
        if not isinstance(value, str):
            raise TypeError(f"{field_name}: требуется строка")

        if not value.strip():
            raise ValueError(f"{field_name}: значение не может быть пустым")