from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.orm import Autores, Libros

def get_autores(session: Session, nombre: str = None):
    stmt = select(Autores)
    if nombre:
        stmt = stmt.where(Autores.nombre.ilike(f"%{nombre}%"))
    return session.execute(stmt).scalars().all()

def create_autor(session: Session, nombre: str, nacionalidad: str | None):
    autor = Autores(nombre=nombre, nacionalidad=nacionalidad)
    session.add(autor)
    session.commit() # Guarda en DB
    session.refresh(autor)
    return autor

def update_autor(session: Session, id_autor: int, nombre: str, nacionalidad: str):
    autor = session.get(Autores, id_autor)
    if autor:
        autor.nombre = nombre
        autor.nacionalidad = nacionalidad
        session.commit() # Guarda cambios
        session.refresh(autor)
    return autor

def delete_autor(session: Session, id_autor: int):
    autor = session.get(Autores, id_autor)
    if autor:
        session.delete(autor)
        session.commit() # Borra de DB
        return True
    return False

def autores_con_libros(session: Session):
    stmt = (
        select(Autores.id_autor, Autores.nombre, func.count(Libros.id_libro).label("total_libros"))
        .join(Libros).group_by(Autores.id_autor)
    )
    return session.execute(stmt).all()