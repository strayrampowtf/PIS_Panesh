from driver import Driver
from driver_mapper import DriverMapper

class Driver_rep_DB:
    def __init__(self, connection):
        self.__connection = connection

    def get_by_id(self, driver_id):
        if type(driver_id) is not int or driver_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

        with self.__connection.transaction():
            with self.__connection.cursor() as cursor:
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

        with self.__connection.transaction():
            with self.__connection.cursor() as cursor:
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

        with self.__connection.transaction():
            with self.__connection.cursor() as cursor:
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
        with self.__connection.transaction():
            with self.__connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM drivers WHERE id = %s",
                    (driver_id,),
                )

                if cursor.rowcount == 0:
                    raise KeyError(f"Водитель с ID {driver_id} не найден")
    def get_count(self):
        with self.__connection.transaction():
            with self.__connection.cursor() as cursor:
                cursor.execute("SELECT COUNT(*) FROM drivers")
                (count,) = cursor.fetchone()

        return count

    def get_k_n_short_list(self, k, n):
        if type(k) is not int or k <= 0:
            raise ValueError("Номер страницы должен быть положительным целым числом")

        if type(n) is not int or n <= 0:
            raise ValueError("Размер страницы должен быть положительным целым числом")

        offset = (k - 1) * n

        with self.__connection.transaction():
            with self.__connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT last_name, first_name, patronymic, experience_years
                    FROM drivers
                    ORDER BY id
                    LIMIT %s OFFSET %s
                    """,
                    (n, offset),
                )
                rows = cursor.fetchall()

        return [DriverMapper.to_summary(Driver(row)) for row in rows]