from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from app.model import user
from app.model.user import User, CreateAndUpdateUser
from app.data_base.user_repository import UserRepository
from app.dependencies import get_client_repository

router = APIRouter(
    prefix="/users"
)

@router.get("/", response_model=list[User])
async def get_users(
   repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):
   
   users = await repository.list_users()

   if not users:
     raise HTTPException(status_code=404, detail="No users found")
   
   return users

@router.get("/{user_id}", response_model=User | None)
async def get_user_by_id(
   user_id: int,
   repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):

   user = await repository.get_user_by_id(user_id)

   if not user:
     raise HTTPException(status_code=404, detail="User not found")
    
   return user

@router.post("/", response_model=User, status_code=201)
async def create_user(
   user_data: CreateAndUpdateUser,
   repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):

   new_user = await repository.create_user(user_data)

   if not new_user:
    raise HTTPException(status_code=400, detail="Failed to create user")

   return new_user

@router.put("/{user_id}", response_model=User | None)
async def update_user(
   user_id: int,
   user_data: CreateAndUpdateUser,
   repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):

   updated_user = await repository.update_user(user_id, user_data)

   if not updated_user:
     raise HTTPException(status_code=404, detail="User not found")

   return updated_user

@router.delete("/{user_id}", status_code=204)
async def delete_user(
   user_id: int,
   repository: Annotated[UserRepository, Depends(get_client_repository)]
   ):

   deleted = await repository.delete_user(user_id)

   if not deleted:
     raise HTTPException(status_code=404, detail="User not found")


# Sobre o async e await abordado no curso juntamente com SQlite3:
# A biblioteca sqlite3 não é assíncrona, então o uso de async e await aqui é apenas 
# para manter a consistência com o FastAPI, que é assíncrono. 
# Em operações de banco de dados que podem ser bloqueantes, 
# o ideal é usar uma biblioteca assíncrona como aaiosqlite ou 
# databases para interagir com o SQLite de forma assíncrona.