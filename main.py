import os
from pathlib import Path

from driver_db_adapter import DriverDbAdapter
from driver_query_decorator import DriverQueryDecorator
from driver_rep_db import Driver_rep_DB
from driver_repository import DriverRepository
from json_storage import JsonStorage
from postgres_database import PostgresDatabase
from yaml_storage import YamlStorage


def show_drivers(repository):
    for driver_id, driver in repository.get_all().items():
        print(f"   ID {driver_id} -> {driver}")

    filtered = DriverQueryDecorator(repository, min_experience=10, sort_by="last_name")
    print("   Стаж от 10 лет, первая страница:", filtered.get_count(), "всего")
    for summary in filtered.get_k_n_short_list(1, 5):
        print("  ", summary)


def demonstrate_database(repository):
    database = PostgresDatabase()
    passfile = Path(os.environ["APPDATA"]) / "postgresql" / "pis_lab2.pgpass"
    database.connect(
        host="127.0.0.1",
        port=5432,
        dbname="pis_lab2",
        user="postgres",
        passfile=str(passfile),
        connect_timeout=5,
    )
    try:
        with database.transaction(force_rollback=True):
            with database.cursor() as cursor:
                cursor.execute("""
                    CREATE TEMP TABLE drivers (
                        id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                        last_name text, first_name text, patronymic text,
                        experience_years integer
                    ) ON COMMIT DROP
                """)
            sql_repository = Driver_rep_DB(database)
            storage = DriverDbAdapter(sql_repository)
            print(
                "4. DriverRepository -> DriverDbAdapter -> временная таблица PostgreSQL"
            )
            repository.write_all(storage)
            query = DriverQueryDecorator(
                sql_repository, min_experience=10, sort_by="last_name"
            )
            print("   По SQL стаж от 10 лет:", query.get_count())
            print(
                "5. PostgreSQL -> DriverDbAdapter -> DriverRepository, ID назначает БД"
            )
            repository.read_all(storage)
            show_drivers(repository)
        print("Транзакция отменена, постоянная таблица не изменялась.")
    finally:
        database.close()


def main():
    root = Path(__file__).parent
    source = root / "drivers_test.json"
    target = root / "drivers_test.yaml"
    if not source.is_file():
        raise FileNotFoundError(source)

    repository = DriverRepository()
    print("1. JsonStorage.read() -> DriverRepository -> объекты Driver", source)
    repository.read_all(JsonStorage(source))
    show_drivers(repository)

    print(
        "2. DriverRepository -> DriverMapper.to_dict() -> YamlStorage.write()", target
    )
    repository.write_all(YamlStorage(target))
    print(target.read_text(encoding="utf-8"))

    print("3. Читаем YAML обратно в тот же репозиторий")
    repository.read_all(YamlStorage(target))
    show_drivers(repository)
    demonstrate_database(repository)


if __name__ == "__main__":
    main()
