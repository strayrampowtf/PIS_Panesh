import os
from pathlib import Path
from tempfile import TemporaryDirectory

from driver import Driver
from driver_db_adapter import DriverDbAdapter
from driver_query_decorator import DriverQueryDecorator
from driver_rep_db import Driver_rep_DB
from driver_rep_json import Driver_rep_json
from driver_rep_yaml import Driver_rep_yaml
from postgres_database import PostgresDatabase


def demonstrate_file_filter():
    with TemporaryDirectory() as directory:
        root = Path(directory)

        for name, repository_class, filename in (
            ("JSON", Driver_rep_json, "drivers.json"),
            ("YAML", Driver_rep_yaml, "drivers.yaml"),
        ):
            path = root / filename
            repository = repository_class(path)
            storage = "JsonStorage" if name == "JSON" else "YamlStorage"
            print(f"\n=== {name} ===")
            print(f"Временный файл: {path}")
            print("1. Строка → Driver → add() → запись в памяти")

            driver_ids = []
            for source in ("Сидоров;Сергей;;15", "Иванов;Иван;;5", "Петров;Пётр;;10"):
                driver = Driver(source)
                driver_id = repository.add(driver)
                driver_ids.append(driver_id)
                print(f"   {source!r} → ID {driver_id}: {driver}")

            print(f"2. write_all() → DriverRepository → {storage}.write() → файл")
            repository.write_all()
            print(path.read_text(encoding="utf-8").rstrip())

            print(
                f"3. read_all() → {storage}.read() → DriverRepository → объекты Driver"
            )
            loaded = repository_class(path)
            loaded.read_all()
            for driver_id in driver_ids:
                driver = loaded.get_by_id(driver_id)
                print(f"   get_by_id({driver_id}) → {type(driver).__name__}: {driver}")

            print("4. DriverQueryDecorator → файловый репозиторий → DriverRepository")
            print("   В памяти: стаж от 10 лет → сортировка по фамилии → страницы")

            filtered = DriverQueryDecorator(
                loaded, min_experience=10, sort_by="last_name"
            )

            count = filtered.get_count()
            first_page = filtered.get_k_n_short_list(1, 1)
            second_page = filtered.get_k_n_short_list(2, 1)

            assert loaded.get_count() == 3
            assert count == 2
            assert [item.last_name for item in first_page] == ["Петров"]
            assert [item.last_name for item in second_page] == ["Сидоров"]
            assert filtered.get_k_n_short_list(3, 1) == []

            print(f"   get_count() → {count} из {loaded.get_count()} записей")
            print(f"   get_k_n_short_list(1, 1) → DriverSummary: {first_page[0]}")
            print(f"   get_k_n_short_list(2, 1) → DriverSummary: {second_page[0]}")


def main():
    demonstrate_file_filter()
    print("\n=== PostgreSQL ===")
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
        print("Driver_rep_DB → PostgresDatabase.cursor() → SQL → PostgreSQL")

        with database.transaction(force_rollback=True):
            driver_id = repository.add(Driver("Иванов;Иван;Иванович;5"))
            print(f"Добавили ID {driver_id}:", repository.get_by_id(driver_id))
            print("Записей в транзакции:", repository.get_count())

        with database.transaction(force_rollback=True):
            database_repository = Driver_rep_DB(database)
            filtered_repository = DriverDbAdapter(
                DriverQueryDecorator(
                    database_repository,
                    min_experience=10,
                    sort_by="last_name",
                )
            )

            print("DriverDbAdapter → DriverQueryDecorator → Driver_rep_DB")
            print("SQL: фильтр от 10 лет → сортировка по фамилии → страница")
            initial_count = filtered_repository.get_count()

            database_repository.add(Driver("Сидоров;Сергей;;15"))
            database_repository.add(Driver("Иванов;Иван;;5"))
            database_repository.add(Driver("Петров;Пётр;;10"))

            count = filtered_repository.get_count()
            assert count == initial_count + 2
            print("Водителей со стажем от 10 лет:", count)

            page = filtered_repository.get_k_n_short_list(1, count)
            names = [driver.last_name for driver in page]
            assert len(page) == count
            assert names.index("Петров") < names.index("Сидоров")
            print("По фамилии:", ", ".join(str(driver) for driver in page))
    finally:
        database.close()


if __name__ == "__main__":
    main()
