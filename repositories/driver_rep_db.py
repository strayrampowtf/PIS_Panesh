from domain.driver import Driver
from domain.driver_mapper import DriverMapper


class Driver_rep_DB:
    def __init__(self, database):
        self.__database = database

    def fetch_records(self):
        with self.__database.cursor() as cursor:
            cursor.execute(
                "SELECT id, last_name, first_name, patronymic, experience_years "
                "FROM drivers ORDER BY id"
            )
            fields = [column.name for column in cursor.description[1:]]
            return [
                {"id": row[0], "driver": dict(zip(fields, row[1:]))}
                for row in cursor.fetchall()
            ]

    def insert_records(self, records):
        with self.__database.transaction():
            for record in records:
                self.add(Driver(record["driver"]))

    def get_by_id(self, driver_id):
        if type(driver_id) is not int or driver_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

        with self.__database.cursor() as cursor:
            cursor.execute(
                """
                SELECT last_name, first_name, patronymic, experience_years
                FROM drivers
                WHERE id = %s
                """,
                (driver_id,),
            )
            row = cursor.fetchone()

        if row is None:
            raise KeyError(f"Водитель с ID {driver_id} не найден")

        return Driver(row)

    def add(self, driver):
        if not isinstance(driver, Driver):
            raise TypeError("Необходимо передать объект Driver")
        values = (
            driver.last_name,
            driver.first_name,
            driver.patronymic,
            driver.experience_years,
        )

        with self.__database.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO drivers
                    (last_name, first_name, patronymic, experience_years)
                VALUES (%s, %s, %s, %s)
                RETURNING id
                """,
                values,
            )
            (driver_id,) = cursor.fetchone()
        return driver_id

    def replace(self, driver_id, driver):
        if not isinstance(driver, Driver):
            raise TypeError("Необходимо передать объект Driver")

        values = (
            driver.last_name,
            driver.first_name,
            driver.patronymic,
            driver.experience_years,
            driver_id,
        )

        with self.__database.cursor() as cursor:
            cursor.execute(
                """
                UPDATE drivers
                SET last_name = %s,
                    first_name = %s,
                    patronymic = %s,
                    experience_years = %s
                WHERE id = %s
                """,
                values,
            )

            if cursor.rowcount == 0:
                raise KeyError(f"Водитель с ID {driver_id} не найден")

    def delete(self, driver_id):
        with self.__database.cursor() as cursor:
            with self.__database.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM drivers WHERE id = %s",
                    (driver_id,),
                )

                if cursor.rowcount == 0:
                    raise KeyError(f"Водитель с ID {driver_id} не найден")

    def get_k_n_short_list(self, k, n, *, min_experience=None, sort_by="id"):
        if type(k) is not int or k <= 0:
            raise ValueError("Номер страницы должен быть положительным целым числом")

        if type(n) is not int or n <= 0:
            raise ValueError("Размер страницы должен быть положительным целым числом")

        order_options = {
            "id": "id",
            "last_name": "last_name, id",
        }

        if sort_by not in order_options:
            raise ValueError("Доступна сортировка по id или last_name")

        order_by = order_options[sort_by]
        where, parameters = self.__experience_filter(min_experience)
        offset = (k - 1) * n

        with self.__database.cursor() as cursor:
            cursor.execute(
                f"""
                SELECT last_name, first_name, patronymic, experience_years
                FROM drivers
                {where}
                ORDER BY {order_by}
                LIMIT %s OFFSET %s
                """,
                (*parameters, n, offset),
            )
            rows = cursor.fetchall()

        return [DriverMapper.to_summary(Driver(row)) for row in rows]

    def get_count(self, *, min_experience=None):
        where, parameters = self.__experience_filter(min_experience)

        with self.__database.cursor() as cursor:
            cursor.execute(f"SELECT COUNT(*) FROM drivers {where}", parameters)
            (count,) = cursor.fetchone()

        return count

    @staticmethod
    def __experience_filter(min_experience):
        if min_experience is None:
            return "", ()

        Driver.validate_experience(min_experience)
        return "WHERE experience_years >= %s", (min_experience,)
