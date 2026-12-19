from fastapi import APIRouter
from app.model.user import User

router = APIRouter(
    prefix="/users"
)

@router.get("/", response_model=list[User])
async def get_users():
    # Retorna uma lista de usuários para emular um DB ou uma fonte de dados para fins de estudo
    users = [
        User(name="John Doe", email="john.doe@example.com", phone="123-456-7890"),
        User(name="Jane Smith", email="jane.smith@example.com", phone="098-765-4321")
    ]
    return users
