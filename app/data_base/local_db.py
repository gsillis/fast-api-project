import sqlite3
from contextlib import contextmanager

class LocalDB():
    def __init__(self, db_name="teclog.db"):
        self.db_name = db_name
        self.initialize_db()

    @contextmanager
    def connect(self):
        connection = sqlite3.connect(self.db_name)

        try:
            yield connection
            connection.commit()

        except Exception as e:
            connection.rollback()
            raise e

        finally:
            connection.close()

    def initialize_db(self):
        with self.connect() as connection:
            cursor = connection.cursor()

            # Comando SQL para criar a tabela clients caso ela não exista
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    phone TEXT
                )
            ''')