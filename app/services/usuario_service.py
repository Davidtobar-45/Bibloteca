from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app.models.tables.usuario import Usuario

# Configuración del contexto de seguridad
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    """
    Convierte la contraseña en un hash seguro.
    Bcrypt tiene un límite de 72 caracteres, por lo que truncamos por seguridad.
    """
    return pwd_context.hash(password[:72])

def verify_password(password: str, hashed: str):
    """
    Verifica si la contraseña coincide con el hash almacenado.
    """
    return pwd_context.verify(password, hashed)

def crear_usuario(session: Session, email: str, password: str):
    """
    Crea un nuevo usuario en la base de datos con la contraseña hasheada.
    """
    usuario = Usuario(
        email=email,
        password=hash_password(password)
    )
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario

def obtener_usuario_por_email(session: Session, email: str):
    """
    Busca un usuario por su correo electrónico.
    """
    return session.query(Usuario).filter(Usuario.email == email).first()