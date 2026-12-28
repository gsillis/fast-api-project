from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Form
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

from app.data_base.user_repository import UserRepository
from app.model.user import CreateAndUpdateUser
from app.dependencies import get_user_repository

BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

router = APIRouter(
    prefix="/register"
)

@router.get("/", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse(
        request,
        "registro.html"
    )

@router.post("/")
async def register(
    request: Request,
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
    name=Form(...),
    email=Form(...),
    password=Form(...),
    confirm_password=Form(...)
):

    if not all([name, email, password, confirm_password]):
        return templates.TemplateResponse(
            request,
            "registro.html",
            {"error": "Todos os campos são obrigatórios."},
            status_code=400
        )
    
    if password != confirm_password:
        return templates.TemplateResponse(
            request,
            "registro.html",
            {"error": "As senhas não coincidem."},
            status_code=400
        )

    existing_user = await user_repository.search_user_by_email(email)

    if existing_user:
        return templates.TemplateResponse(
            request,
            "registro.html",
            {"error": "Usuário inválido."},
            status_code=400
        )

    user_data = CreateAndUpdateUser(name=name, email=email, password_hash=password)
    
    user = await user_repository.create_user(user_data)

    if user:
        response = RedirectResponse(url="/login", status_code=302)
        return response
    