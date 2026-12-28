from pydantic import BaseModel

class User(BaseModel):
    id_: int
    name: str
    email: str

class CreateAndUpdateUser(BaseModel):
    name: str
    email: str
    password_hash: str | None = None

# TODO: usar no login quando o hash de senha for implementado
class UserInDB(User):
    password_hash: str