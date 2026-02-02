from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.orm import Libros

def get_libros(session: Session, titulo: str = None):
    stmt = select(Libros)
    if titulo:
        stmt = stmt.where(Libros.titulo.ilike(f"%{titulo}%"))
    return session.execute(stmt).scalars().all()

def create_libro(session: Session, **data):
    nuevo_libro = Libros(**data)
    session.add(nuevo_libro)
    session.commit() # Guarda en DB
    session.refresh(nuevo_libro)
    return nuevo_libro

def update_libro(session: Session, id_libro: int, data: dict):
    libro = session.get(Libros, id_libro)
    if libro:
        for key, value in data.items():
            setattr(libro, key, value)
        session.commit() # Guarda cambios
        session.refresh(libro)
    return libro

def delete_libro(session: Session, id_libro: int):
    libro = session.get(Libros, id_libro)
    if libro:
        session.delete(libro)
        session.commit() # Borra de DB
        return True
    return False

def get_libros_por_autor(session: Session, id_autor: int):
    return session.execute(select(Libros).where(Libros.id_autor == id_autor)).scalars().all()