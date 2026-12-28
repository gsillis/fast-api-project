from app.data_base.local_db import LocalDB
from app.model.client import Client, CreateAndUpdateClient

class ClientRepository():
    def __init__(self, database: LocalDB):
        self.db = database

    async def list_clients(self) -> list[Client]:
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Executa uma consulta SQL trazendo os dados da tabela clients 
            cursor.execute("SELECT id, name, email, phone FROM clients")

            rows = cursor.fetchall()

            # List comprehension para criar uma lista de objetos Client a partir das linhas retornadas pela consulta SQL
            clients = [
                Client(id_=row[0], name=row[1], email=row[2], phone=row[3]) 
                for row in rows
            ]
            return clients

    async def get_client_by_id(self, client_id: int) -> Client | None: # Equivalente ao ? em Swift
        with self.db.connect() as connection: 
            cursor = connection.cursor()
                    
            # Consulta com clausula WHERE para buscar um usuário específico pelo ID
            cursor.execute(
                "SELECT id, name, email, phone FROM clients WHERE id = ?", (client_id,)
            )
        
            row = cursor.fetchone()

            if row:
                return Client(id_=row[0], name=row[1], email=row[2], phone=row[3])
            return None

    async def create_client(self, client: CreateAndUpdateClient) -> Client: 
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Insere um novo usuário na tabela clients            
            cursor.execute(
                "INSERT INTO clients (name, email, phone) VALUES (?, ?, ?)",
                (client.name, client.email, client.phone)
            )
            client_id = cursor.lastrowid

            return Client(id_=client_id, name=client.name, email=client.email, phone=client.phone)

    async def update_client(self, client_id: int, client: CreateAndUpdateClient) -> Client | None:
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Atualiza os dados de um usuário específico pelo ID
            cursor.execute(
                "UPDATE clients SET name = ?, email = ?, phone = ? WHERE id = ?",
                (client.name, client.email, client.phone, client_id)
            )

            if cursor.rowcount == 0:
                return None

            return Client(id_=client_id, name=client.name, email=client.email, phone=client.phone)

    async def delete_client(self, client_id: int) -> bool:
        with self.db.connect() as connection: 
            cursor = connection.cursor()

            # Deleta um usuário específico pelo ID
            cursor.execute(
                "DELETE FROM clients WHERE id = ?", (client_id,)
            )

            return cursor.rowcount > 0