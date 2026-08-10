# Seguimiento de Incidencias

Aplicación web orientada a servicios para el registro y seguimiento de incidencias. El proyecto implementa una arquitectura cliente-servidor, una API REST, persistencia de datos mediante PostgreSQL y despliegue mediante contenedores Podman.

## Descripción

El sistema permite registrar, consultar, modificar y eliminar incidencias mediante una interfaz web. El frontend consume una API REST desarrollada con FastAPI, mientras que el backend utiliza PostgreSQL para almacenar la información de forma persistente.

El proyecto fue desarrollado como parte de la asignatura **Aplicaciones Web Orientadas a Servicios**.

---

## Objetivo

Desarrollar una aplicación web funcional que integre:

* Una interfaz web para el usuario.
* Una API REST.
* Persistencia de información.
* Operaciones CRUD.
* Pruebas automatizadas.
* Contenedores para frontend, backend y base de datos.
* Documentación del proyecto.

---

## Tecnologías utilizadas

### Frontend

* HTML5
* CSS3
* JavaScript
* Nginx

### Backend

* Python 3.12
* FastAPI
* SQLAlchemy
* Pydantic
* Uvicorn

### Base de datos

* PostgreSQL 16

### Contenedores

* Podman
* Podman Compose / Compose compatible

### Pruebas

* Pytest
* FastAPI TestClient
* SQLite para aislamiento de las pruebas automatizadas

### Control de versiones

* Git
* GitHub

---

## Arquitectura

La aplicación está compuesta por tres servicios principales:

```text
                 ┌─────────────────────┐
                 │      Navegador      │
                 └──────────┬──────────┘
                            │
                       HTTP :8080
                            │
                 ┌──────────▼──────────┐
                 │      Frontend       │
                 │   Nginx + HTML/JS   │
                 └──────────┬──────────┘
                            │
                      /api/*
                            │
                 ┌──────────▼──────────┐
                 │       Backend       │
                 │ FastAPI + SQLAlchemy│
                 └──────────┬──────────┘
                            │
                    PostgreSQL :5432
                            │
                 ┌──────────▼──────────┐
                 │      Base de datos  │
                 │      PostgreSQL     │
                 └─────────────────────┘
```

Los servicios se comunican mediante una red interna de Podman llamada `incident-net`.

---

## Funcionalidades

El sistema permite realizar las operaciones CRUD sobre las incidencias:

* Registrar una incidencia.
* Consultar todas las incidencias.
* Consultar una incidencia por ID.
* Modificar una incidencia.
* Eliminar una incidencia.

Cada incidencia contiene:

* ID
* Título
* Descripción
* Categoría
* Prioridad
* Estado
* Fecha de creación
* Fecha de actualización

### Prioridades disponibles

* Baja
* Media
* Alta
* Crítica

### Estados disponibles

* Abierta
* En proceso
* Resuelta
* Cerrada

---

## API REST

La API se encuentra disponible mediante el backend en:

```text
http://localhost:8000
```

También puede accederse a través del frontend mediante el proxy configurado en Nginx:

```text
http://localhost:8080/api
```

### Endpoints

| Método | Endpoint                | Descripción                   |
| ------ | ----------------------- | ----------------------------- |
| GET    | `/api/health`           | Verificar el estado de la API |
| GET    | `/api/incidencias`      | Listar incidencias            |
| GET    | `/api/incidencias/{id}` | Consultar una incidencia      |
| POST   | `/api/incidencias`      | Crear una incidencia          |
| PUT    | `/api/incidencias/{id}` | Actualizar una incidencia     |
| DELETE | `/api/incidencias/{id}` | Eliminar una incidencia       |

### Documentación Swagger

FastAPI proporciona documentación interactiva mediante Swagger:

```text
http://localhost:8000/docs
```

---

## Persistencia

La aplicación utiliza PostgreSQL como sistema de almacenamiento.

Los datos se almacenan en un volumen de Podman:

```text
incident-db-data
```

Esto permite conservar la información aunque los contenedores sean recreados.

Las variables de configuración de PostgreSQL se manejan mediante un archivo `.env`.

El archivo `.env` real **no se incluye en GitHub** por seguridad. Se proporciona un archivo:

```text
container/.env.example
```

como plantilla de configuración.

---

## Estructura del proyecto

```text
seguimiento-incidencias/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   └── incidencias.py
│   │   ├── crud.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   ├── tests/
│   │   └── test_incidencias.py
│   ├── Containerfile
│   └── requirements.txt
│
├── frontend/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── app.js
│   ├── index.html
│   ├── nginx.conf
│   └── Containerfile
│
├── container/
│   ├── .env.example
│   ├── podman-compose.yml
│   └── run-manual.sh
│
├── .gitignore
└── README.md
```

---

## Ejecución con Podman

### Requisitos

Se requiere tener instalado:

* Podman
* Un proveedor compatible con Compose
* Git

### Configuración

Ingresar al directorio:

```powershell
cd container
```

Crear el archivo `.env` a partir de `.env.example`:

```powershell
Copy-Item .env.example .env
```

### Construir los contenedores

```powershell
podman compose -f podman-compose.yml build
```

### Iniciar la aplicación

```powershell
podman compose -f podman-compose.yml up -d
```

### Verificar los contenedores

```powershell
podman ps
```

Los tres servicios deben encontrarse en ejecución y con estado saludable:

```text
incident-db
incident-backend
incident-frontend
```

### Detener la aplicación

```powershell
podman compose -f podman-compose.yml down
```

> El volumen de PostgreSQL no se elimina al detener los servicios, por lo que los datos persistentes se conservan.

---

## Ejecución manual

También se incluye el script:

```text
container/run-manual.sh
```

para levantar los servicios manualmente cuando sea necesario.

---

## Healthchecks

Los contenedores incluyen verificaciones de salud.

### PostgreSQL

Comprueba que PostgreSQL esté disponible mediante `pg_isready`.

### Backend

Comprueba:

```text
/api/health
```

La respuesta esperada es:

```json
{
  "status": "ok"
}
```

### Frontend

Comprueba que Nginx pueda responder correctamente en el puerto `8080`.

---

## Pruebas automatizadas

El proyecto incluye pruebas automatizadas para verificar el funcionamiento de la API.

Las pruebas cubren:

* Creación de incidencias.
* Listado de incidencias.
* Consulta por ID.
* Consulta de una incidencia inexistente.
* Modificación de incidencias.
* Modificación de una incidencia inexistente.
* Eliminación de incidencias.
* Eliminación de una incidencia inexistente.
* Validación de datos inválidos.

Para ejecutar las pruebas dentro del contenedor:

```powershell
podman exec incident-backend pytest -q /app/tests
```

Resultado esperado:

```text
9 passed
```

Las pruebas utilizan SQLite de forma aislada para evitar depender de la base de datos PostgreSQL utilizada por el entorno de ejecución.

---

## Verificación de la API

### Healthcheck

```powershell
Invoke-WebRequest http://localhost:8000/api/health -UseBasicParsing
```

Respuesta esperada:

```json
{"status":"ok"}
```

### Consulta mediante el frontend

```powershell
Invoke-WebRequest http://localhost:8080/api/health -UseBasicParsing
```

### Consulta de incidencias

```powershell
Invoke-WebRequest http://localhost:8080/api/incidencias -UseBasicParsing
```

---

## Evidencias

El proyecto cuenta con evidencias de:

* Construcción de imágenes mediante Podman.
* Ejecución de los contenedores.
* Estado `healthy` de los servicios.
* Funcionamiento del frontend.
* Funcionamiento de la API REST.
* Operaciones CRUD.
* Pruebas automatizadas.
* Persistencia mediante PostgreSQL.
* Documentación de la API mediante Swagger.

---

## Puertos utilizados

| Servicio   | Puerto |
| ---------- | -----: |
| Frontend   | `8080` |
| Backend    | `8000` |
| PostgreSQL | `5432` |

El puerto `5432` es utilizado internamente por la red de contenedores y no necesita publicarse al host.

---

## Repositorio

El código fuente del proyecto se encuentra disponible en GitHub:

`https://github.com/jorgepmacevedotorres567-crypto/seguimiento-incidencias`

---

## Conclusión

El proyecto integra una aplicación web orientada a servicios con frontend, backend, API REST y persistencia mediante PostgreSQL. La solución se encuentra contenedorizada mediante Podman, cuenta con operaciones CRUD, pruebas automatizadas, healthchecks y documentación para facilitar su instalación, ejecución y revisión.
