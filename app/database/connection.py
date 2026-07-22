import psycopg2

from app.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
)


class Database:

    _connection = None

    @classmethod
    def get_connection(cls):

        if cls._connection is None:

            cls._connection = psycopg2.connect(
                host=DB_HOST,
                port=DB_PORT,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD,
            )

        return cls._connection

    @classmethod
    def get_cursor(cls):

        return cls.get_connection().cursor()

    @classmethod
    def commit(cls):

        cls.get_connection().commit()

    @classmethod
    def close(cls):

        if cls._connection:

            cls._connection.close()
            cls._connection = None