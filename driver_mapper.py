from driver_summary import DriverSummary
from field_validator import FieldValidator


class DriverMapper:
    @staticmethod
    def to_summary(last_name, first_name, patronymic):
        FieldValidator.validate_required_string(last_name, "Фамилия")
        FieldValidator.validate_required_string(first_name, "Имя")
        FieldValidator.validate_optional_string(patronymic, "Отчество")

        first_initial = first_name.strip()[0]

        if patronymic is None:
            patronymic_initial = None
        else:
            patronymic_initial = patronymic.strip()[0]

        return DriverSummary(
            last_name,
            first_initial,
            patronymic_initial,
        )