from contextlib import contextmanager

import psycopg


class PostgresDatabase:
    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.__connection = None

        return cls.__instance

    def connect(self, **settings):
        if self.__connection is not None and not self.__connection.closed:
            raise RuntimeError("Подключение к PostgreSQL уже открыто")

        self.__connection = psycopg.connect(**settings)

    def close(self):
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None

    def __get_connection(self):
        if self.__connection is None or self.__connection.closed:
            raise RuntimeError("Сначала откройте подключение к PostgreSQL")

        return self.__connection

    def transaction(self, *, force_rollback=False):
        return self.__get_connection().transaction(force_rollback=force_rollback)

    @contextmanager
    def cursor(self):
        connection = self.__get_connection()

        with connection.transaction():
            with connection.cursor() as cursor:
                yield cursor
