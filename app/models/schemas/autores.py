from pydantic import BaseModel
from typing import Optional

class AutorCreate(BaseModel):
    nombre: str
    nacionalidad: Optional[str] = None

class AutorOut(AutorCreate):
    id_autor: int

    class Config:
        from_attributes = True
