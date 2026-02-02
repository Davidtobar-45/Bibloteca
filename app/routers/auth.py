from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.dependencies import get_session
from app.core.security import crear_token
from app.services.usuario_service import (
    obtener_usuario_por_email,
    verify_password
)

router = APIRouter(tags=["Autenticación"])

@router.post("/login")
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    usuario = obtener_usuario_por_email(session, form.username)

    if not usuario or not verify_password(form.password, usuario.password):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = crear_token({"sub": usuario.email})
    return {
        "access_token": token,
        "token_type": "bearer"
    }
