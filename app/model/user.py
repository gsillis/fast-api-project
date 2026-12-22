from pydantic import BaseModel

class User(BaseModel):
    id_: int
    name: str
    email: str
    phone: str

class CreateAndUpdateUser(BaseModel):
    name: str
    email: str
    phone: str