from app.data_base.local_db import LocalDB
from app.model.user import User, CreateAndUpdateUser

class UserRepository():
    def __init__(self, database: LocalDB):
        self.db = database

    async def list_users(self) -> list[User]:
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Executa uma consulta SQL trazendo os dados da tabela users 
            cursor.execute("SELECT id, name, email, phone FROM users")

            rows = cursor.fetchall()

            # List comprehension para criar uma lista de objetos User a partir das linhas retornadas pela consulta SQL
            users = [
                User(id_=row[0], name=row[1], email=row[2], phone=row[3]) 
                for row in rows
            ]
            return users

    async def get_user_by_id(self, user_id: int) -> User | None: # Equivalente ao ? em Swift
        with self.db.connect() as connection: 
            cursor = connection.cursor()
                    
            # Consulta com clausula WHERE para buscar um usuário específico pelo ID
            cursor.execute(
                "SELECT id, name, email, phone FROM users WHERE id = ?", (user_id,)
            )
        
            row = cursor.fetchone()

            if row:
                return User(id_=row[0], name=row[1], email=row[2], phone=row[3])
            return None

    async def create_user(self, user: CreateAndUpdateUser) -> User: 
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Insere um novo usuário na tabela users            
            cursor.execute(
                "INSERT INTO users (name, email, phone) VALUES (?, ?, ?)",
                (user.name, user.email, user.phone)
            )
            user_id = cursor.lastrowid

            return User(id_=user_id, name=user.name, email=user.email, phone=user.phone)

    async def update_user(self, user_id: int, user: CreateAndUpdateUser) -> User | None:
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Atualiza os dados de um usuário específico pelo ID
            cursor.execute(
                "UPDATE users SET name = ?, email = ?, phone = ? WHERE id = ?",
                (user.name, user.email, user.phone, user_id)
            )

            if cursor.rowcount == 0:
                return None

            return User(id_=user_id, name=user.name, email=user.email, phone=user.phone)

    async def delete_user(self, user_id: int) -> bool:
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Deleta um usuário específico pelo ID
            cursor.execute(
                "DELETE FROM users WHERE id = ?", (user_id,)
            )

            return cursor.rowcount > 0