from fastapi import Depends
from typing import Annotated

from app.data_base.local_db import LocalDB
from app.data_base.client_repository import ClientRepository
from app.data_base.user_repository import UserRepository

data_base = LocalDB()

def get_database() -> LocalDB:
    return data_base

# Dependency Injection para fornecer uma instância do repository
def get_client_repository(db: Annotated[LocalDB, Depends(get_database)]) -> ClientRepository:
    return ClientRepository(db)

def get_user_repository(db: Annotated[LocalDB, Depends(get_database)]) -> UserRepository:
    return UserRepository(db)
