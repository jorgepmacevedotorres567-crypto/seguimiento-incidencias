"""
Pruebas de la API de Incidencias.

NOTA: Estas pruebas usan una base de datos SQLite en memoria SOLO para
aislar y automatizar la ejecución de pruebas unitarias sin depender de
un servidor PostgreSQL externo. El entorno real de la aplicación
(contenedores Podman) usa PostgreSQL, como exige el proyecto.
"""
import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_crear_incidencia():
    payload = {
        "titulo": "Fallo en login",
        "descripcion": "El botón de login no responde",
        "categoria": "Software",
        "prioridad": "Alta",
        "estado": "Abierta",
    }
    r = client.post("/api/incidencias", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["titulo"] == "Fallo en login"
    assert data["id"] is not None


def test_listar_incidencias():
    client.post("/api/incidencias", json={
        "titulo": "A", "descripcion": "desc", "categoria": "Red",
        "prioridad": "Baja", "estado": "Abierta"
    })
    r = client.get("/api/incidencias")
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_obtener_incidencia_por_id():
    creada = client.post("/api/incidencias", json={
        "titulo": "B", "descripcion": "desc", "categoria": "Red",
        "prioridad": "Media", "estado": "Abierta"
    }).json()
    r = client.get(f"/api/incidencias/{creada['id']}")
    assert r.status_code == 200
    assert r.json()["titulo"] == "B"


def test_obtener_incidencia_inexistente():
    r = client.get("/api/incidencias/9999")
    assert r.status_code == 404


def test_modificar_incidencia():
    creada = client.post("/api/incidencias", json={
        "titulo": "C", "descripcion": "desc", "categoria": "Red",
        "prioridad": "Media", "estado": "Abierta"
    }).json()
    r = client.put(f"/api/incidencias/{creada['id']}", json={"estado": "Resuelta"})
    assert r.status_code == 200
    assert r.json()["estado"] == "Resuelta"


def test_modificar_incidencia_inexistente():
    r = client.put("/api/incidencias/9999", json={"estado": "Resuelta"})
    assert r.status_code == 404


def test_eliminar_incidencia():
    creada = client.post("/api/incidencias", json={
        "titulo": "D", "descripcion": "desc", "categoria": "Red",
        "prioridad": "Baja", "estado": "Abierta"
    }).json()
    r = client.delete(f"/api/incidencias/{creada['id']}")
    assert r.status_code == 204
    r2 = client.get(f"/api/incidencias/{creada['id']}")
    assert r2.status_code == 404


def test_eliminar_incidencia_inexistente():
    r = client.delete("/api/incidencias/9999")
    assert r.status_code == 404


def test_validacion_datos_invalidos():
    r = client.post("/api/incidencias", json={"titulo": "", "descripcion": "x", "categoria": "y"})
    assert r.status_code == 422
