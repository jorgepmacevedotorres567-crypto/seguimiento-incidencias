# Sistema de Seguimiento de Incidencias

Aplicación web orientada a servicios para el registro y seguimiento de incidencias. El sistema permite crear, consultar, modificar y eliminar incidencias mediante una interfaz web conectada a una API REST, con persistencia de información en PostgreSQL y ejecución mediante contenedores Podman.

## Descripción

El proyecto implementa una arquitectura cliente-servidor compuesta por tres servicios principales:

* **Frontend:** interfaz web desarrollada con HTML, CSS y JavaScript, servida mediante Nginx.
* **Backend:** API REST desarrollada con Python y FastAPI.
* **Base de datos:** PostgreSQL para el almacenamiento persistente de las incidencias.

Los servicios se ejecutan mediante contenedores Podman y se comunican a través de una red interna.

## Objetivo general

Desarrollar una aplicación web orientada a servicios que permita gestionar incidencias mediante operaciones CRUD, integrando una API REST, una base de datos persistente y contenedores para facilitar su ejecución y despliegue.

## Funcionalidades

La aplicación permite:

* Registrar nuevas incidencias.
* Consultar las incidencias registradas.
* Consultar una incidencia específica mediante su identificador.
* Modificar incidencias existentes.
* Eliminar incidencias.
* Seleccionar la prioridad de una incidencia.
* Seleccionar el estado de una incidencia.
* Mostrar las incidencias registradas desde la interfaz web.
* Validar los datos enviados a la API.
* Comprobar el estado de funcionamiento del backend mediante un endpoint de salud.

## Tecnologías utilizadas

### Frontend

* HTML5
* CSS3
* JavaScript
* Nginx

### Backend

* Python 3.12
* FastAPI
* Uvicorn
* SQLAlchemy
* Pydantic

### Base de datos

* PostgreSQL 16

### Contenedores

* Podman
* Podman Compose
* Containerfile

### Pruebas

* Pytest
* FastAPI TestClient
* SQLite utilizado únicamente para aislar las pruebas automatizadas

> El entorno real de ejecución utiliza PostgreSQL dentro de un contenedor Podman.

## Arquitectura

La aplicación utiliza una arquitectura de tres componentes:

```text
                        ┌─────────────────────┐
                        │       Usuario       │
                        │     Navegador web   │
                        └──────────┬──────────┘
                                   │
                                   │ HTTP
                                   ▼
                        ┌─────────────────────┐
                        │  incident-frontend  │
                        │       Nginx         │
                        │      Puerto 8080    │
                        └──────────┬──────────┘
                                   │
                                   │ /api
                                   ▼
                        ┌─────────────────────┐
                        │  incident-backend   │
                        │   FastAPI/Uvicorn   │
                        │      Puerto 8000    │
                        └──────────┬──────────┘
                                   │
                                   │ SQLAlchemy
                                   ▼
                        ┌─────────────────────┐
                        │     incident-db     │
                        │     PostgreSQL      │
                        │       Puerto 5432   │
                        └─────────────────────┘
```

Los tres contenedores utilizan la red:

```text
container_incident-net
```

El acceso desde el equipo del usuario se realiza mediante los puertos publicados:

* Frontend: `http://localhost:8080`
* Backend: `http://localhost:8000`
* Documentación de la API: `http://localhost:8000/docs`

## Estructura del proyecto

```text
proyecto/
├── .gitignore
├── README.md
│
├── backend/
│   ├── Containerfile
│   ├── requirements.txt
│   ├── app/
│   │   ├── __init__.py
│   │   ├── crud.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── incidencias.py
│   │
│   └── tests/
│       ├── __init__.py
│       └── test_incidencias.py
│
├── container/
│   ├── .env
│   ├── .env.example
│   ├── podman-compose.yml
│   └── run-manual.sh
│
└── frontend/
    ├── Containerfile
    ├── index.html
    ├── nginx.conf
    ├── css/
    │   └── style.css
    └── js/
        └── app.js
```

## Modelo de datos

La entidad principal del sistema es `Incidencia`.

Cada incidencia contiene:

| Campo                 | Descripción                             |
| --------------------- | --------------------------------------- |
| `id`                  | Identificador único                     |
| `titulo`              | Título de la incidencia                 |
| `descripcion`         | Descripción del problema                |
| `categoria`           | Categoría de la incidencia              |
| `prioridad`           | Baja, Media, Alta o Crítica             |
| `estado`              | Abierta, En proceso, Resuelta o Cerrada |
| `fecha_creacion`      | Fecha de creación                       |
| `fecha_actualizacion` | Fecha de última actualización           |

La información se almacena en PostgreSQL mediante SQLAlchemy.

## API REST

La API utiliza el prefijo:

```text
/api/incidencias
```

### Salud del servicio

```http
GET /api/health
```

Respuesta:

```json
{
  "status": "ok"
}
```

### Crear incidencia

```http
POST /api/incidencias
```

Ejemplo:

```json
{
  "titulo": "Error en inicio de sesión",
  "descripcion": "El usuario no puede iniciar sesión.",
  "categoria": "Autenticación",
  "prioridad": "Alta",
  "estado": "Abierta"
}
```

Respuesta esperada:

```text
201 Created
```

### Listar incidencias

```http
GET /api/incidencias
```

Devuelve las incidencias registradas.

### Obtener una incidencia

```http
GET /api/incidencias/{incidencia_id}
```

Permite consultar una incidencia específica mediante su identificador.

### Actualizar una incidencia

```http
PUT /api/incidencias/{incidencia_id}
```

Permite modificar los datos de una incidencia existente.

### Eliminar una incidencia

```http
DELETE /api/incidencias/{incidencia_id}
```

Respuesta esperada:

```text
204 No Content
```

## Validación

La API utiliza modelos Pydantic para validar los datos recibidos.

Entre las validaciones implementadas se encuentran:

* Título obligatorio.
* Título de máximo 200 caracteres.
* Descripción obligatoria.
* Categoría obligatoria.
* Categoría de máximo 100 caracteres.
* Valores controlados para prioridad.
* Valores controlados para estado.

Las solicitudes con datos inválidos son rechazadas por la API.

## Contenedores Podman

El proyecto utiliza tres contenedores:

```text
incident-db
incident-backend
incident-frontend
```

### Base de datos

```text
PostgreSQL 16 Alpine
```

### Backend

```text
Python 3.12
FastAPI
Uvicorn
```

### Frontend

```text
Nginx Alpine
```

Cada componente cuenta con su propio `Containerfile`.

## Variables de entorno

Las variables de configuración de PostgreSQL se encuentran en:

```text
container/.env
```

Ejemplo:

```text
POSTGRES_USER=incident_user
POSTGRES_PASSWORD=incident_pass
POSTGRES_DB=incident_db
DATABASE_URL=postgresql://incident_user:incident_pass@incident-db:5432/incident_db
```

El archivo `.env` se encuentra excluido del repositorio mediante `.gitignore`.

Para compartir la configuración sin incluir credenciales reales se proporciona:

```text
container/.env.example
```

## Persistencia

PostgreSQL utiliza un volumen de Podman:

```text
incident-db-data
```

Este volumen permite conservar los datos de la aplicación aunque los contenedores sean recreados.

## Healthchecks

Los contenedores cuentan con comprobaciones de salud.

### PostgreSQL

Comprueba que PostgreSQL esté disponible mediante `pg_isready`.

### Backend

Comprueba:

```http
/api/health
```

El endpoint responde:

```json
{
  "status": "ok"
}
```

### Frontend

Comprueba que Nginx pueda responder correctamente en el puerto `8080`.

Cuando los servicios funcionan correctamente, `podman ps` muestra los contenedores como:

```text
healthy
```

## Ejecución con Podman

### Requisitos

Se requiere tener instalado:

* Podman
* Un proveedor compatible con Compose

### Levantar el proyecto

Desde la carpeta `container`:

```powershell
cd container
podman compose -f podman-compose.yml up -d
```

También es posible construir las imágenes antes de iniciar los servicios:

```powershell
podman compose -f podman-compose.yml build
podman compose -f podman-compose.yml up -d
```

### Verificar los contenedores

```powershell
podman ps
```

Se deben observar:

```text
incident-db
incident-backend
incident-frontend
```

y sus estados deben aparecer como `healthy` después de completar los respectivos healthchecks.

### Acceso al sistema

Frontend:

```text
http://localhost:8080
```

API:

```text
http://localhost:8000
```

Documentación interactiva de FastAPI:

```text
http://localhost:8000/docs
```

## Pruebas automatizadas

El proyecto incluye pruebas automatizadas para validar las operaciones principales de la API.

Las pruebas cubren:

1. Creación de una incidencia.
2. Listado de incidencias.
3. Consulta de una incidencia por ID.
4. Consulta de una incidencia inexistente.
5. Modificación de una incidencia.
6. Modificación de una incidencia inexistente.
7. Eliminación de una incidencia.
8. Eliminación de una incidencia inexistente.
9. Validación de datos inválidos.

Las pruebas pueden ejecutarse dentro del contenedor del backend mediante:

```powershell
podman exec incident-backend pytest -q /app/tests
```

Resultado de la ejecución:

```text
.........                                                                [100%]
9 passed in 1.58s
```

Esto confirma que las nueve pruebas automatizadas implementadas fueron ejecutadas correctamente.

## Pruebas funcionales

Además de las pruebas automatizadas, se verificó el funcionamiento de la aplicación mediante la interfaz web.

Se realizaron las siguientes operaciones:

* Creación de una incidencia.
* Consulta de la incidencia registrada.
* Edición de una incidencia.
* Eliminación de una incidencia.
* Verificación del estado de los servicios.
* Verificación de los endpoints de la API.

También se verificó el acceso a:

```text
http://localhost:8000/api/health
```

y:

```text
http://localhost:8080/api/health
```

Ambos endpoints respondieron correctamente:

```json
{
  "status": "ok"
}
```

La ruta:

```text
http://localhost:8080/api/incidencias
```

también fue comprobada mediante Nginx como proxy hacia el backend.

## Evidencias

Durante la validación del proyecto se obtuvieron evidencias de:

* Aplicación web funcionando.
* Registro de incidencias.
* Edición de incidencias.
* Eliminación de incidencias.
* Contenedores Podman ejecutándose correctamente.
* Estado `healthy` de los servicios.
* Respuesta del endpoint de salud.
* Ejecución de las pruebas automatizadas.
* Resultado de `9 passed`.

Las capturas correspondientes forman parte de la evidencia de funcionamiento del proyecto.

## Consideraciones de seguridad

El archivo:

```text
container/.env
```

no debe publicarse en el repositorio cuando contenga credenciales o información específica del entorno.

Por este motivo, `.env` se encuentra incluido en `.gitignore` y se proporciona `.env.example` como plantilla de configuración.

## Detención de los servicios

Para detener los servicios:

```powershell
podman compose -f podman-compose.yml down
```

Para detenerlos y eliminar también los volúmenes definidos por Compose:

```powershell
podman compose -f podman-compose.yml down -v
```

> El segundo comando elimina la persistencia de PostgreSQL, por lo que debe utilizarse únicamente cuando se desee reiniciar completamente la base de datos.

## Autor

**Jorge Pablo Moisés Acevedo Torres**

Proyecto académico para la asignatura:

**Aplicaciones Web Orientadas a Servicios**

Universidad Politécnica del Valle de Toluca.

## Conclusión

El proyecto integra una aplicación web funcional orientada a servicios mediante una arquitectura cliente-servidor, una API REST, persistencia en PostgreSQL y contenedores Podman.

La solución cumple con las operaciones CRUD requeridas, cuenta con validación de datos, pruebas automatizadas, healthchecks y documentación para su ejecución.
