from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_session
from app.services import libro_service
from app.models.schemas.libros import LibroOut, LibroCreate

router = APIRouter(prefix="/libros", tags=["Libros"])

@router.get("", response_model=list[LibroOut])
def listar_libros(titulo: str = None, session: Session = Depends(get_session)):
    return libro_service.get_libros(session, titulo)

@router.post("", response_model=LibroOut)
def crear_libro(data: LibroCreate, session: Session = Depends(get_session)):
    return libro_service.create_libro(session, **data.dict())

@router.put("/{id_libro}", response_model=LibroOut)
def actualizar_libro(id_libro: int, data: LibroCreate, session: Session = Depends(get_session)):
    libro = libro_service.update_libro(session, id_libro, data.dict())
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return libro

@router.delete("/{id_libro}")
def eliminar_libro(id_libro: int, session: Session = Depends(get_session)):
    if not libro_service.delete_libro(session, id_libro):
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return {"mensaje": "Eliminado"}

@router.get("/autor/{id_autor}", response_model=list[LibroOut])
def libros_por_autor(id_autor: int, session: Session = Depends(get_session)):
    return libro_service.get_libros_por_autor(session, id_autor)