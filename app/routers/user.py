from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from app.model import user
from app.model.user import User
from app.data_base.user_repository import UserRepository
from app.dependencies import get_client_repository

router = APIRouter(
    prefix="/users"
)

@router.get("/", response_model=list[User])
async def get_users(
   client_repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):
   
   users = await client_repository.list_users()

   if not users:
     raise HTTPException(status_code=404, detail="No users found")
   
   return users

@router.get("/{user_id}", response_model=User | None)
async def get_user_by_id(
   user_id: int,
   client_repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):

   user = await client_repository.get_user_by_id(user_id)

   if not user:
     raise HTTPException(status_code=404, detail="User not found")
    
   return user


# Sobre o async e await abordado no curso juntamente com SQlite3:
# A biblioteca sqlite3 não é assíncrona, então o uso de async e await aqui é apenas 
# para manter a consistência com o FastAPI, que é assíncrono. 
# Em operações de banco de dados que podem ser bloqueantes, 
# o ideal é usar uma biblioteca assíncrona como aaiosqlite ou 
# databases para interagir com o SQLite de forma assíncrona.