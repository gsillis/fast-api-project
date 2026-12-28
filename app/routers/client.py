from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.model.client import Client, CreateAndUpdateClient
from app.data_base.client_repository import ClientRepository
from app.dependencies import get_client_repository
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

api_router = APIRouter(
    prefix="/api/clients"
)

front_router = APIRouter(
    prefix="/clients"
)

@api_router.get("/", response_model=list[Client])
async def get_clients(
   repository: Annotated[ClientRepository, Depends(get_client_repository)]
   ):
   
   clients = await repository.list_clients()
   
   return clients

@api_router.get("/{client_id}", response_model=Client | None)
async def get_client_by_id(
   client_id: int,
   repository: Annotated[ClientRepository, Depends(get_client_repository)]
   ):

   client = await repository.get_client_by_id(client_id)

   if not client:
     raise HTTPException(status_code=404, detail="Client not found")
    
   return client

@api_router.post("/", response_model=Client, status_code=201)
async def create_client(
   client_data: CreateAndUpdateClient,
   repository: Annotated[ClientRepository, Depends(get_client_repository)]
   ):

   new_client = await repository.create_client(client_data)

   if not new_client:
    raise HTTPException(status_code=400, detail="Failed to create client")

   return new_client

@api_router.put("/{client_id}", response_model=Client | None)
async def update_client(
   client_id: int,
   client_data: CreateAndUpdateClient,
   repository: Annotated[ClientRepository, Depends(get_client_repository)]
   ):

   updated_client = await repository.update_client(client_id, client_data)

   if not updated_client:
     raise HTTPException(status_code=404, detail="Client not found")

   return updated_client

@api_router.delete("/{client_id}", status_code=204)
async def delete_client(
   client_id: int,
   repository: Annotated[ClientRepository, Depends(get_client_repository)]
   ):

   deleted = await repository.delete_client(client_id)

   if not deleted:
     raise HTTPException(status_code=404, detail="Client not found")

@front_router.get("/", response_class=HTMLResponse)
async def list_clients(
    request: Request,
    repository: Annotated[ClientRepository, Depends(get_client_repository)]
):
    clients = await repository.list_clients()

    return templates.TemplateResponse(
       request,
        "clientes.html",
        {
            "request": request,
            "clientes": clients
        }
    )

@front_router.get("/create", response_class=HTMLResponse)
async def create_client_form(
    request: Request
):
    return templates.TemplateResponse(
        request,
        "clientes-form.html",
        {
            "request": request,
            "cliente": None
        }
    )

@front_router.get("/{client_id}", response_class=HTMLResponse)
async def get_client_detail(
    client_id: int,
    request: Request,
    repository: Annotated[ClientRepository, Depends(get_client_repository)]
):
    client = await repository.get_client_by_id(client_id)

    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    return templates.TemplateResponse(
        request,
        "clientes-form.html",
        {
            "request": request,
            "cliente": client
        }
    )
# Sobre o async e await abordado no curso juntamente com SQlite3:
# A biblioteca sqlite3 não é assíncrona, então o uso de async e await aqui é apenas 
# para manter a consistência com o FastAPI, que é assíncrono. 
# Em operações de banco de dados que podem ser bloqueantes, 
# o ideal é usar uma biblioteca assíncrona como aaiosqlite ou 
# databases para interagir com o SQLite de forma assíncrona.