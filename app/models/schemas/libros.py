from pydantic import BaseModel
from typing import Optional
from datetime import date

class LibroCreate(BaseModel):
    titulo: str
    id_autor: int
    fecha_publicacion: Optional[date] = None
    numero_paginas: Optional[int] = None
    isbn: Optional[str] = None

class LibroOut(LibroCreate):
    id_libro: int

    class Config:
        from_attributes = True
