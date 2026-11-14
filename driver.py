from driver_mapper import DriverMapper
from field_validator import FieldValidator

from driver_mapper import DriverMapper
from field_validator import FieldValidator


class Driver:
    def __init__(self, data):
        last_name, first_name, patronymic, experience_years = (
            DriverMapper.to_fields(data)
        )

        Driver.validate_last_name(last_name)
        Driver.validate_first_name(first_name)
        Driver.validate_patronymic(patronymic)
        Driver.validate_experience(experience_years)

        self.__last_name = last_name.strip()
        self.__first_name = first_name.strip()

        if patronymic is None:
            self.__patronymic = None
        else:
            self.__patronymic = patronymic.strip()

        self.__experience_years = experience_years

    @property
    def last_name(self):
        return self.__summary.last_name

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
    def validate_last_name(last_name):
        FieldValidator.validate_required_string(last_name, "Фамилия")

    @staticmethod
    def validate_first_name(first_name):
        FieldValidator.validate_required_string(first_name, "Имя")

    @staticmethod
    def validate_patronymic(patronymic):
        FieldValidator.validate_optional_string(patronymic, "Отчество")

    @staticmethod
    def validate_experience(experience_years):
        FieldValidator.validate_experience(experience_years)

    def to_short_string(self):
        summary = DriverMapper.to_summary(
            self.last_name,
            self.first_name,
            self.patronymic,
        )

        return summary.to_short_string()

    def __str__(self):
        full_name = f"{self.last_name} {self.first_name}"

        if self.patronymic is not None:
            full_name = f"{full_name} {self.patronymic}"

        return f"{full_name}, стаж: {self.experience_years} лет"

    def __eq__(self, other):
        if not isinstance(other, Driver):
            return NotImplemented

        return (
            self.last_name == other.last_name
            and self.first_name == other.first_name
            and self.patronymic == other.patronymic
            and self.experience_years == other.experience_years
        )