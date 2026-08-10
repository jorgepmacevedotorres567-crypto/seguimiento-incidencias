import enum
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base


class Prioridad(str, enum.Enum):
    baja = "Baja"
    media = "Media"
    alta = "Alta"
    critica = "Crítica"


class Estado(str, enum.Enum):
    abierta = "Abierta"
    en_proceso = "En proceso"
    resuelta = "Resuelta"
    cerrada = "Cerrada"


class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    descripcion = Column(Text, nullable=False)
    categoria = Column(String(100), nullable=False)
    prioridad = Column(Enum(Prioridad, name="prioridad_enum"), nullable=False, default=Prioridad.media)
    estado = Column(Enum(Estado, name="estado_enum"), nullable=False, default=Estado.abierta)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())
    fecha_actualizacion = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
