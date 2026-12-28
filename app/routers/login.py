from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Form
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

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
async def login(request: Request, email=Form(...), password=Form(...)):
   # apenas para fins de testes iniciais
   
   if email == "admin@techlog.com" and password == "admin":
    response = RedirectResponse(url="/", status_code=302)
    response.set_cookie(key="session_token", value="token123", httponly=True)
    return response

   return templates.TemplateResponse(
      request,
        "login.html",
        {
            "error": "Email ou senha inválidos",
        }, 
        status_code=401)
