from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, usuarios, autores, libros

def create_app() -> FastAPI:
    app = FastAPI(
        title="📚 API Biblioteca",
        description="API REST para la gestión de autores, libros y usuarios",
        version="1.0.0"
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # RUTAS: Aquí añadimos el prefijo que faltaba
    app.include_router(auth.router, prefix="/auth")
    app.include_router(usuarios.router)
    app.include_router(autores.router)
    app.include_router(libros.router)

    @app.get("/", tags=["Root"])
    def root():
        return {"mensaje": "API Biblioteca en ejecución", "docs": "/docs"}

    return app

app = create_app()