from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.routers import user

app = FastAPI(
    title="Tech Log Solutions",
    description="CRM para Tech Log Solutions",
    version="1.0.0"
)

app.include_router(user.router)

# O código abaixo está comentado, pois é apenas um exemplo usado no inicio do curso
# @app.get("/")
# async def health_check():
#     return {"message : ok"}

# retorna uma página html
# @app.get("/front", response_class=HTMLResponse)
# async def front():
#     html_content = """
#     <!DOCTYPE html>
#     <html>
#         <head>
#             <title>Tech Log Solutions</title>
#         </head>
#         <body>
#             <h1>Welcome to Tech Log Solutions CRM</h1>
#             <p>This is the front page of the CRM application.</p>
#         </body>
#     </html>
#     """
#     return HTMLResponse(content=html_content, status_code=200)