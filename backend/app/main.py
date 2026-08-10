from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import incidencias

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Seguimiento de Incidencias API",
    description="API REST para el registro y seguimiento de incidencias",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(incidencias.router)


@app.get("/api/health", tags=["Salud"])
def health():
    return {"status": "ok"}
