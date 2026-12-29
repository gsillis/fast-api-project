from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Form
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

from app.data_base.user_repository import UserRepository
from app.dependencies import get_user_repository

BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

router = APIRouter(
    prefix="/login"
)

@router.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(
        request,
        "login.html",
        {
            "request": request,
            "title": "Login - Tech Log Solutions",
            "description": "Página de login do CRM para Tech Log Solutions",
            "versao": "1.0.0"
        }
    )

@router.post("/")
async def login(
   request: Request, 
   user_repository: Annotated[UserRepository, Depends(get_user_repository)],
   email=Form(...), 
   password=Form(...),
   ):

   user = await user_repository.search_user_by_email_and_password(email, password)
   
   if user:
    response = RedirectResponse(url="/", status_code=302)
    response.set_cookie(key="session_token", value="token_senha", httponly=True)
    return response

   return templates.TemplateResponse(
      request,
        "login.html",
        {
            "error": "Email ou senha inválidos",
        }, 
        status_code=401)
