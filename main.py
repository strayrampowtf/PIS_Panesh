import os
from pathlib import Path
from postgres_database import PostgresDatabase

from driver import Driver
from driver_rep_db import Driver_rep_DB


def main():
    passfile = Path(os.environ["APPDATA"]) / "postgresql" / "pis_lab2.pgpass"

    database = PostgresDatabase()
    assert database is PostgresDatabase()
    print("Singleton: оба вызова вернули один объект")

    database.connect(
        host="127.0.0.1",
        port=5432,
        dbname="pis_lab2",
        user="postgres",
        passfile=str(passfile),
        connect_timeout=5,
    )

    try:
        repository = Driver_rep_DB(database)

        with database.transaction(force_rollback=True):
            driver_id = repository.add(Driver("Иванов;Иван;Иванович;5"))
            print(f"Добавили ID {driver_id}:", repository.get_by_id(driver_id))
            print("Записей в транзакции:", repository.get_count())
    finally:
        database.close()

if __name__ == "__main__":
    main()