from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_session
from app.services import autor_service
from app.models.schemas.autores import AutorOut, AutorCreate

router = APIRouter(prefix="/autores", tags=["Autores"])

@router.get("", response_model=list[AutorOut])
def listar_autores(nombre: str = None, session: Session = Depends(get_session)):
    return autor_service.get_autores(session, nombre)

@router.post("", response_model=AutorOut)
def crear_autor(data: AutorCreate, session: Session = Depends(get_session)):
    return autor_service.create_autor(session, data.nombre, data.nacionalidad)

@router.put("/{id_autor}", response_model=AutorOut)
def actualizar_autor(id_autor: int, data: AutorCreate, session: Session = Depends(get_session)):
    autor = autor_service.update_autor(session, id_autor, data.nombre, data.nacionalidad)
    if not autor:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return autor

@router.delete("/{id_autor}")
def eliminar_autor(id_autor: int, session: Session = Depends(get_session)):
    if not autor_service.delete_autor(session, id_autor):
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return {"mensaje": "Eliminado"}