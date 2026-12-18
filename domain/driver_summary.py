from domain.field_validator import FieldValidator


class DriverSummary:
    def __init__(self, last_name, first_initial, patronymic_initial):
        FieldValidator.validate_required_string(last_name, "Фамилия")
        FieldValidator.validate_initial(first_initial, "Инициал имени")

        if patronymic_initial is not None:
            FieldValidator.validate_initial(
                patronymic_initial,
                "Инициал отчества",
            )

        self.__last_name = last_name.strip()
        self.__first_initial = first_initial
        self.__patronymic_initial = patronymic_initial

    @property
    def last_name(self):
        return self.__last_name

    @property
    def first_initial(self):
        return self.__first_initial

    @property
    def patronymic_initial(self):
        return self.__patronymic_initial

    def to_short_string(self):
        initials = f"{self.first_initial}."

        if self.patronymic_initial is not None:
            initials = f"{initials}{self.patronymic_initial}."

        return f"{self.last_name} {initials}"

    def __str__(self):
        return self.to_short_string()
