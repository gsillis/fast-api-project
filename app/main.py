from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates # é um mecanismo de template web para Python
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.routers import client, login, register
from app.middleware.authentication_middleware import AuthenticationMiddleware

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")


app = FastAPI(
    title="Tech Log Solutions",
    description="CRM para Tech Log Solutions",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.add_middleware(AuthenticationMiddleware)

app.include_router(client.api_router)
app.include_router(client.front_router)
app.include_router(login.router)
app.include_router(register.router)

@app.get("/health")
async def health_check():
    return {"message": "ok"}

@app.get("/", response_class=HTMLResponse)
async def front_page(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",  
        {
            "title": "Tech Log Solutions", 
            "description": "CRM para Tech Log Solutions", 
            "versao": "1.0.0"
        })

@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie(key="session_token")
    return response