from app.core.database import engine, Base

# 👇 SOLO IMPORTA LOS MODELOS QUE EXISTEN
from app.models.tables.usuario import Usuario

print("Creando tablas...")
Base.metadata.create_all(bind=engine)
print("Tablas creadas correctamente")
