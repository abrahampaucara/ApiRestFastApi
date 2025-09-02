from pydantic import BaseModel, EmailStr
from typing import Optional

# ------------------------------
# Schema para crear un usuario
# ------------------------------
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# ------------------------------
# Schema para respuesta de usuario
# ------------------------------
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = {
        "from_attributes": True   # reemplaza orm_mode=True de Pydantic v1
    }

# ------------------------------
# Schema para login
# ------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str

# ------------------------------
# Schema opcional para actualización de usuario
# ------------------------------
class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
