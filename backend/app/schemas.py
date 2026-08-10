from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from app.models import Prioridad, Estado


class IncidenciaBase(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=200)
    descripcion: str = Field(..., min_length=1)
    categoria: str = Field(..., min_length=1, max_length=100)
    prioridad: Prioridad = Prioridad.media
    estado: Estado = Estado.abierta


class IncidenciaCreate(IncidenciaBase):
    pass


class IncidenciaUpdate(BaseModel):
    titulo: Optional[str] = Field(None, min_length=1, max_length=200)
    descripcion: Optional[str] = Field(None, min_length=1)
    categoria: Optional[str] = Field(None, min_length=1, max_length=100)
    prioridad: Optional[Prioridad] = None
    estado: Optional[Estado] = None


class IncidenciaOut(IncidenciaBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    fecha_creacion: datetime
    fecha_actualizacion: Optional[datetime] = None
