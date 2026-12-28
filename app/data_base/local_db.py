import sqlite3
from contextlib import contextmanager

class LocalDB:
    def __init__(self, db_name="teclog.db"):
        self.db_name = db_name
        self._initialize_db()

    @contextmanager
    def connect(self):
        connection = sqlite3.connect(self.db_name)

        try:
            yield connection
            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def _initialize_db(self):
        with self.connect() as connection:
            cursor = connection.cursor()

            self._create_clients(cursor)

            self._create_users(cursor)

           
    def _create_clients(self, cursor: sqlite3.Cursor):
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT
            )
        ''')

    def _create_users(self, cursor: sqlite3.Cursor):
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        ''')
