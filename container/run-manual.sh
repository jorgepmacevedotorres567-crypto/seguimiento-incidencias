#!/bin/bash
# Alternativa manual sin podman-compose.
# Ejecutar desde la raíz del proyecto.
set -e

POSTGRES_USER=incident_user
POSTGRES_PASSWORD=incident_pass
POSTGRES_DB=incident_db

echo "[1/6] Creando red..."
podman network create incident-net || true

echo "[2/6] Creando volumen..."
podman volume create incident-db-data || true

echo "[3/6] Levantando PostgreSQL..."
podman run -d --name incident-db \
  --network incident-net \
  -e POSTGRES_USER=$POSTGRES_USER \
  -e POSTGRES_PASSWORD=$POSTGRES_PASSWORD \
  -e POSTGRES_DB=$POSTGRES_DB \
  -v incident-db-data:/var/lib/postgresql/data \
  docker.io/library/postgres:16-alpine

echo "[4/6] Construyendo imagen backend..."
podman build -t incident-backend:latest ./backend

echo "[5/6] Levantando backend..."
podman run -d --name incident-backend \
  --network incident-net \
  -e DATABASE_URL="postgresql://$POSTGRES_USER:$POSTGRES_PASSWORD@incident-db:5432/$POSTGRES_DB" \
  -p 8000:8000 \
  incident-backend:latest

echo "[6/6] Construyendo y levantando frontend..."
podman build -t incident-frontend:latest ./frontend
podman run -d --name incident-frontend \
  --network incident-net \
  -p 8080:8080 \
  incident-frontend:latest

echo "Listo. Frontend: http://localhost:8080  Backend/Swagger: http://localhost:8000/docs"
