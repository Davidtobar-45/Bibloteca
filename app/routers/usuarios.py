from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_session
from app.models.schemas.usuarios import UsuarioCreate, UsuarioOut
from app.services import usuario_service

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.get("", response_model=list[UsuarioOut])
def listar_usuarios(session: Session = Depends(get_session)):
    """Obtiene la lista de todos los usuarios registrados."""
    return session.query(usuario_service.Usuario).all()

@router.post("/registrar", response_model=UsuarioOut)
def registrar_usuario(
    data: UsuarioCreate,
    session: Session = Depends(get_session)
):
    """Registra un nuevo usuario verificando que el email no esté duplicado."""
    if usuario_service.obtener_usuario_por_email(session, data.email):
        raise HTTPException(status_code=400, detail="El correo ya está registrado")

    return usuario_service.crear_usuario(
        session,
        data.email,
        data.password
    )

@router.delete("/{id_usuario}")
def eliminar_usuario(id_usuario: int, session: Session = Depends(get_session)):
    """Elimina un usuario por su ID."""
    usuario = session.get(usuario_service.Usuario, id_usuario)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    session.delete(usuario)
    session.commit()
    return {"mensaje": "Usuario eliminado correctamente"}