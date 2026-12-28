from app.data_base.local_db import LocalDB
from app.model.client import User, CreateAndUpdateUser

class UserRepository:
    def __init__(self, database: LocalDB):
        self.db = database

    def search_user_by_email_and_password(self, email: str, password_hash: str) -> User | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id, name, email FROM users WHERE email = ? AND password_hash = ?",
                (email, password_hash)
            )

            row = cursor.fetchone()

            if row:
                return User(id_=row[0], name=row[1], email=row[2])
            return None