from app.data_base.local_db import LocalDB
from app.model.user import User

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
                User(id=row[0], name=row[1], email=row[2], phone=row[3]) 
                for row in rows
            ]
            return users

    async def get_user_by_id(self, user_id: int) -> User | None: # Equivalente ao ? em Swift
        with self.db.connect() as connection: 
            cursor = connection.cursor()
                    
            # Consulta com clausula WHERE para buscar um usuário específico pelo ID
            cursor.execute("SELECT id, name, email, phone FROM users WHERE id = ?", (user_id,))
        
            row = cursor.fetchone()

            if row:
                return User(id=row[0], name=row[1], email=row[2], phone=row[3])
            return None