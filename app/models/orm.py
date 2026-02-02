from sqlalchemy.orm import declarative_base, relationship, mapped_column
from sqlalchemy import Integer, String, Date, ForeignKey

Base = declarative_base()


class Autores(Base):
    __tablename__ = "autores"

    id_autor = mapped_column(Integer, primary_key=True, index=True)
    nombre = mapped_column(String(150), nullable=False)
    nacionalidad = mapped_column(String(100), nullable=True)

    libros = relationship(
        "Libros",
        back_populates="autor",
        cascade="all, delete-orphan"
    )


class Libros(Base):
    __tablename__ = "libros"

    id_libro = mapped_column(Integer, primary_key=True, index=True)
    titulo = mapped_column(String(200), nullable=False)
    fecha_publicacion = mapped_column(Date, nullable=True)
    numero_paginas = mapped_column(Integer, nullable=True)
    isbn = mapped_column(String(20), unique=True, nullable=True)

    id_autor = mapped_column(
        Integer,
        ForeignKey("autores.id_autor"),
        nullable=False
    )

    autor = relationship("Autores", back_populates="libros")
