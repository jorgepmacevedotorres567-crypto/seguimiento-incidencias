from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import schemas, crud
from app.database import get_db

router = APIRouter(prefix="/api/incidencias", tags=["Incidencias"])


@router.post("", response_model=schemas.IncidenciaOut, status_code=status.HTTP_201_CREATED)
def crear(incidencia: schemas.IncidenciaCreate, db: Session = Depends(get_db)):
    return crud.crear_incidencia(db, incidencia)


@router.get("", response_model=List[schemas.IncidenciaOut])
def listar(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.obtener_incidencias(db, skip, limit)


@router.get("/{incidencia_id}", response_model=schemas.IncidenciaOut)
def obtener(incidencia_id: int, db: Session = Depends(get_db)):
    incidencia = crud.obtener_incidencia(db, incidencia_id)
    if not incidencia:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incidencia no encontrada")
    return incidencia


@router.put("/{incidencia_id}", response_model=schemas.IncidenciaOut)
def actualizar(incidencia_id: int, incidencia: schemas.IncidenciaUpdate, db: Session = Depends(get_db)):
    actualizada = crud.actualizar_incidencia(db, incidencia_id, incidencia)
    if not actualizada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incidencia no encontrada")
    return actualizada


@router.delete("/{incidencia_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(incidencia_id: int, db: Session = Depends(get_db)):
    eliminada = crud.eliminar_incidencia(db, incidencia_id)
    if not eliminada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incidencia no encontrada")
    return None
