from sqlalchemy.orm import Session
from app import models, schemas


def crear_incidencia(db: Session, data: schemas.IncidenciaCreate) -> models.Incidencia:
    incidencia = models.Incidencia(**data.model_dump())
    db.add(incidencia)
    db.commit()
    db.refresh(incidencia)
    return incidencia


def obtener_incidencias(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Incidencia).order_by(models.Incidencia.id).offset(skip).limit(limit).all()


def obtener_incidencia(db: Session, incidencia_id: int):
    return db.query(models.Incidencia).filter(models.Incidencia.id == incidencia_id).first()


def actualizar_incidencia(db: Session, incidencia_id: int, data: schemas.IncidenciaUpdate):
    incidencia = obtener_incidencia(db, incidencia_id)
    if not incidencia:
        return None
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(incidencia, campo, valor)
    db.commit()
    db.refresh(incidencia)
    return incidencia


def eliminar_incidencia(db: Session, incidencia_id: int):
    incidencia = obtener_incidencia(db, incidencia_id)
    if not incidencia:
        return None
    db.delete(incidencia)
    db.commit()
    return incidencia
