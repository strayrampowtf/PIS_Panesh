import os
from pathlib import Path

import psycopg

from driver import Driver
from driver_rep_db import Driver_rep_DB


def main():
    passfile = Path(os.environ["APPDATA"]) / "postgresql" / "pis_lab2.pgpass"

    with psycopg.connect(
        host="127.0.0.1",
        port=5432,
        dbname="pis_lab2",
        user="postgres",
        passfile=str(passfile),
        connect_timeout=5,
    ) as connection:
        repository = Driver_rep_DB(connection)

        with connection.transaction(force_rollback=True):
            initial_count = repository.get_count()

            first_id = repository.add(Driver("Иванов;Иван;Иванович;5"))
            second_id = repository.add(Driver("Сидоров;Сергей;;7"))
            assert repository.get_count() == initial_count + 2
            print(f"Добавили ID {first_id} и {second_id}")

            assert repository.get_by_id(first_id).last_name == "Иванов"
            print(f"Поиск по ID {first_id}:", repository.get_by_id(first_id))

            page = repository.get_k_n_short_list(1, 2)
            assert len(page) == 2
            print("Первая страница:", ", ".join(str(driver) for driver in page))

            assert repository.get_k_n_short_list(initial_count + 3, 1) == []

            repository.replace(first_id, Driver("Петров;Пётр;;10"))
            assert repository.get_by_id(first_id).last_name == "Петров"
            print(f"После замены ID {first_id}:", repository.get_by_id(first_id))

            repository.delete(first_id)
            assert repository.get_count() == initial_count + 1

            try:
                repository.get_by_id(first_id)
            except KeyError:
                print(f"Удаление ID {first_id} подтверждено")
            else:
                raise AssertionError("Запись осталась в базе")

if __name__ == "__main__":
    main()