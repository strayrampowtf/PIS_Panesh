import os
from pathlib import Path
from tempfile import TemporaryDirectory

from psycopg import OperationalError

from domain.driver import Driver
from repositories.driver_db_adapter import DriverDbAdapter
from repositories.driver_query_decorator import DriverQueryDecorator
from repositories.driver_rep_db import Driver_rep_DB
from repositories.driver_repository import DriverRepository
from storage.json_storage import JsonStorage
from storage.postgres_database import PostgresDatabase
from storage.yaml_storage import YamlStorage


def section(title):
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")


def show_drivers(repository):
    print(f"get_count() -> записей: {repository.get_count()}")
    for driver_id, driver in repository.get_all().items():
        print(f"  ID {driver_id} | {driver}")


def show_pages(repository):
    query = DriverQueryDecorator(repository, min_experience=10, sort_by="last_name")
    print(f"DriverQueryDecorator -> {type(repository).__name__}")
    print(f"Стаж от 10 лет, по фамилии. Найдено: {query.get_count()}")
    for page in range(1, 4):
        summaries = query.get_k_n_short_list(page, 2)
        names = ", ".join(str(item) for item in summaries)
        print(f"  get_k_n_short_list({page}, 2) -> {names or 'пустая страница'}")


def demonstrate_changes(repository):
    driver_id = repository.add(Driver("Орлов;Антон;;8"))
    print(f"add() -> ID {driver_id}")
    print(f"get_by_id({driver_id}) -> {repository.get_by_id(driver_id)}")
    repository.replace(driver_id, Driver("Орлов;Антон;;9"))
    print(f"После replace() -> {repository.get_by_id(driver_id)}")
    repository.delete(driver_id)
    print(f"После delete({driver_id}) осталось записей: {repository.get_count()}")
    try:
        repository.get_by_id(driver_id)
    except KeyError as error:
        print("Ожидаемая ошибка после удаления:", error.args[0])


def verify_saved_drivers(repository, destination, ids=None):
    drivers = repository.get_all()
    selected = list(drivers) if ids is None else ids
    repository.read_all(destination)
    result = repository.get_all()
    if [drivers[key] for key in selected] != list(result.values()):
        raise ValueError("После переноса изменились данные водителей")
    print("Проверка чтением из места назначения прошла успешно")
    show_drivers(repository)


def demonstrate_files(repository, root):
    source = Path(__file__).resolve().parent / "data" / "drivers_test.json"
    json_file = JsonStorage(root / "drivers.json")
    yaml_file = YamlStorage(root / "drivers.yaml")

    section("1. Чтение drivers_test.json и добавление в памяти")
    print("Исходный файл:", source)
    if not source.exists():
        print("Файл отсутствует, начинаем с пустого списка.")
    repository.read_all(JsonStorage(source))
    show_drivers(repository)
    ids = []
    for data in (
        "Сидоров;Сергей;;15",
        "Смирнов;Илья;;7",
        "Петров;Пётр;;10",
        "Белов;Олег;;12",
    ):
        driver = Driver(data)
        driver_id = repository.add(driver)
        ids.append(driver_id)
        print(f"  add() -> ID {driver_id} | {driver}")

    section("2. Поиск, замена и удаление в памяти")
    demonstrate_changes(repository)
    repository.sort_by_last_name()
    print("После sort_by_last_name()")
    show_drivers(repository)
    show_pages(repository)
    repository.write_all(json_file)
    print("Рабочая копия записана в drivers.json")

    section("3. JSON -> YAML | все водители")
    repository.read_all(json_file)
    repository.write_all(yaml_file)
    verify_saved_drivers(repository, yaml_file)
    print("Содержимое drivers.yaml:")
    print((root / "drivers.yaml").read_text(encoding="utf-8").rstrip())

    section("4. YAML -> JSON | только два выбранных ID")
    selected_json = JsonStorage(root / "selected.json")
    selected_ids = [ids[0], ids[2]]
    repository.read_all(yaml_file)
    repository.write_all(selected_json, ids=selected_ids)
    verify_saved_drivers(repository, selected_json, selected_ids)
    print("Содержимое selected.json:")
    print((root / "selected.json").read_text(encoding="utf-8"))
    return json_file, yaml_file


def demonstrate_database(repository, root, json_file, yaml_file):
    section("5. Подключение к PostgreSQL")
    database = PostgresDatabase()
    print("Singleton, оба вызова вернули один объект:", database is PostgresDatabase())
    passfile = Path(os.environ["APPDATA"]) / "postgresql" / "pis_lab2.pgpass"
    try:
        database.connect(
            host="127.0.0.1",
            port=5432,
            dbname="pis_lab2",
            user="postgres",
            passfile=str(passfile),
            connect_timeout=5,
        )
    except OperationalError as error:
        print("Подключиться не удалось. Примеры с БД пропущены.", error)
        return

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
            db_storage = DriverDbAdapter(sql_repository)
            print("DriverDbAdapter -> Driver_rep_DB -> PostgresDatabase")
            print("Временная таблица. При вставке PostgreSQL назначает новые ID.")

            section("6. JSON -> PostgreSQL")
            repository.read_all(json_file)
            repository.write_all(db_storage)
            verify_saved_drivers(repository, db_storage)
            demonstrate_changes(db_storage)
            show_pages(sql_repository)

            section("7. PostgreSQL -> YAML | from_db.yaml")
            export_yaml = YamlStorage(root / "from_db.yaml")
            repository.read_all(db_storage)
            repository.write_all(export_yaml)
            verify_saved_drivers(repository, export_yaml)

            section("8. YAML -> PostgreSQL")
            print("Очищаем только временную таблицу перед повторным импортом.")
            with database.cursor() as cursor:
                cursor.execute("TRUNCATE pg_temp.drivers")
            repository.read_all(yaml_file)
            repository.write_all(db_storage)
            verify_saved_drivers(repository, db_storage)

            section("9. PostgreSQL -> JSON | from_db.json")
            export_json = JsonStorage(root / "from_db.json")
            repository.read_all(db_storage)
            repository.write_all(export_json)
            verify_saved_drivers(repository, export_json)
        print("Транзакция отменена. Постоянные записи не изменились.")
    finally:
        database.close()


def main():
    repository = DriverRepository()
    with TemporaryDirectory() as directory:
        root = Path(directory)
        print("Один DriverRepository на все примеры. Временная папка:", root)
        json_file, yaml_file = demonstrate_files(repository, root)
        demonstrate_database(repository, root, json_file, yaml_file)
    print("Временные файлы удалены. Исходный drivers_test.json сохранён без изменений.")


if __name__ == "__main__":
    main()
