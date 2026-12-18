class FieldValidator:
    @staticmethod
    def validate_required_string(value, field_name):
        if not isinstance(value, str):
            raise TypeError(f"{field_name}: требуется строка")

        if not value.strip():
            raise ValueError(f"{field_name}: значение не может быть пустым")

    @staticmethod
    def validate_optional_string(value, field_name):
        if value is None:
            return

        FieldValidator.validate_required_string(value, field_name)

    @staticmethod
    def validate_initial(value, field_name):
        FieldValidator.validate_required_string(value, field_name)

        if len(value) != 1:
            raise ValueError(f"{field_name}: требуется один символ")

    @staticmethod
    def validate_experience(value):
        if type(value) is not int:
            raise TypeError("Стаж должен быть целым числом")

        if value < 0:
            raise ValueError("Стаж не может быть отрицательным")
