from fastapi import Request
from fastapi.responses import RedirectResponse
from starlette.middleware.base import BaseHTTPMiddleware

# Middleware de autenticação para proteger rotas que requerem login
# Este middleware verifica se o usuário está autenticado antes de permitir o acesso a determinadas rotas. 
# Se o usuário não estiver autenticado, ele será redirecionado para a página de login.

class AuthenticationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
       url_path = request.url.path

       if url_path.startswith("/login") or url_path.startswith("/register"):
           return await call_next(request)
       
       token = request.cookies.get("session_token")

       if token != "token_senha":
           return RedirectResponse(url="/login", status_code=303)
       
       return await call_next(request)