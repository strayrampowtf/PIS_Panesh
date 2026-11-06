import json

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
    @classmethod
    def from_string(cls, data):
        if not isinstance(data, str):
            raise TypeError("Данные должны быть строкой")

        parts = data.split(";")

        if len(parts) != 4:
            raise ValueError("Строка должна содержать четыре значения через точку с запятой")

        last_name, first_name, patronymic, experience_text = parts

        if patronymic == "":
            patronymic = None

        try:
            experience_years = int(experience_text)
        except ValueError:
            raise ValueError("Стаж в строке должен быть целым числом") from None

        return cls(last_name, first_name, patronymic, experience_years)

    @classmethod
    def from_json(cls, data):
        if not isinstance(data, str):
            raise TypeError("JSON должен быть строкой")

        try:
            values = json.loads(data)
        except json.JSONDecodeError:
            raise ValueError("Некорректный формат JSON") from None

        if not isinstance(values, dict):
            raise ValueError("JSON должен содержать объект с полями водителя")

        required_fields = {
            "last_name",
            "first_name",
            "patronymic",
            "experience_years",
        }

        if set(values) != required_fields:
            raise ValueError("JSON должен содержать только четыре поля водителя")

        return cls(
            values["last_name"],
            values["first_name"],
            values["patronymic"],
            values["experience_years"],
        )