import json

from driver_summary import DriverSummary



class DriverMapper:
    @staticmethod
    def to_fields(data):
        if isinstance(data, str):
            try:
                data = json.loads(data)
            except json.JSONDecodeError:
                parts = data.split(";")

                if len(parts) != 4:
                    raise ValueError(
                        "Ожидается JSON или строка из четырёх значений через точку с запятой"
                    )

                last_name, first_name, patronymic, experience_text = parts

                if patronymic == "":
                    patronymic = None

                try:
                    experience_years = int(experience_text)
                except ValueError:
                    raise ValueError(
                        "Стаж в строке должен быть целым числом"
                    ) from None

                return last_name, first_name, patronymic, experience_years

        if isinstance(data, dict):
            required_fields = {
                "last_name",
                "first_name",
                "patronymic",
                "experience_years",
            }

            if set(data) != required_fields:
                raise ValueError(
                    "Данные должны содержать только четыре поля водителя"
                )

            return (
                data["last_name"],
                data["first_name"],
                data["patronymic"],
                data["experience_years"],
            )

        if isinstance(data, (list, tuple)):
            if len(data) != 4:
                raise ValueError("Требуется четыре значения водителя")

            return tuple(data)

        raise TypeError(
            "Ожидается строка, словарь, список или кортеж"
        )


    @staticmethod
    def to_summary(driver):
        first_initial = driver.first_name[0]

        if driver.patronymic is None:
            patronymic_initial = None
        else:
            patronymic_initial = driver.patronymic[0]

        return DriverSummary(
            driver.last_name,
            first_initial,
            patronymic_initial,
        )
    @staticmethod
    def to_dict(driver):
        return {
            "last_name": driver.last_name,
            "first_name": driver.first_name,
            "patronymic": driver.patronymic,
            "experience_years": driver.experience_years,
        }