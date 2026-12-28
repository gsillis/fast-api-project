from app.data_base.local_db import LocalDB
from app.model.user import User, CreateAndUpdateUser

class UserRepository:
    def __init__(self, database: LocalDB):
        self.db = database

    async def search_user_by_email_and_password(self, email: str, password_hash: str) -> User | None:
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

    async def search_user_by_email(self, email: str) -> User | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id, name, email FROM users WHERE email = ?",
                (email,)
            )

            row = cursor.fetchone()

            if row:
                return User(id_=row[0], name=row[1], email=row[2])
            return None
    
    async def create_user(self, user_data: CreateAndUpdateUser) -> User:
        with self.db.connect() as connection:
            cursor = connection.cursor()

            cursor.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (user_data.name, user_data.email, user_data.password_hash)
            )

            user_id = cursor.lastrowid

            return User(id_=user_id, name=user_data.name, email=user_data.email)