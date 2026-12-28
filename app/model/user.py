from pydantic import BaseModel

class User(BaseModel):
    id_: int
    name: str
    email: str
    password_hash: str

class CreateAndUpdateUser(BaseModel):
    name: str
    email: str
    password_hash: str | None = None