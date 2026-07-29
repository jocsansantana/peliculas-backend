# Catálogo de Películas — Backend (Django REST API)

API REST desarrollada con Django y Django REST Framework para la gestión de un catálogo de Películas y Directores, con autenticación mediante OAuth 2.0.

## Tecnologías

- Django + Django REST Framework
- django-oauth-toolkit (OAuth 2.0)
- django-cors-headers
- SQLite (base de datos local)
- Pillow (manejo de imágenes)

## Modelos

- *Director*: nombre, nacionalidad, fecha de nacimiento
- *Película*: título, año de estreno, género, duración, póster, director (relación uno a muchos)

## Instalación

1. Clonar el repositorio:


git clone <URL-de-este-repo>
cd peliculas-backend


2. Crear y activar entorno virtual:


python -m venv .venv
# Windows
.venv\Scripts\Activate.ps1
# Mac/Linux
source .venv/bin/activate


3. Instalar dependencias:


pip install -r requirements.txt


4. Aplicar migraciones:


python manage.py migrate


5. Crear superusuario (para acceder al admin y probar login):


python manage.py createsuperuser


6. Levantar el servidor:


python manage.py runserver


La API estará disponible en http://127.0.0.1:8000/api/

## Configurar OAuth2

1. Ir a http://127.0.0.1:8000/admin/oauth2_provider/application/
2. Crear una nueva Application:
   - *Client type*: Public
   - *Authorization grant type*: Resource owner password-based
   - *Redirect uris*: (dejar vacío o http://localhost:5173/callback)
3. Copiar el *Client ID* generado y colocarlo en el .env del frontend

## Endpoints principales

| Método | Endpoint | Descripción | Autenticación |
|---|---|---|---|
| GET | /api/peliculas/ | Listar películas | No |
| GET | /api/peliculas/{id}/ | Ver una película | No |
| POST | /api/peliculas/ | Crear película | Sí (Bearer token) |
| PUT/PATCH | /api/peliculas/{id}/ | Editar película | Sí (Bearer token) |
| DELETE | /api/peliculas/{id}/ | Eliminar película | Sí (Bearer token) |
| GET | /api/directores/ | Listar directores | No |
| POST | /api/directores/ | Crear director | Sí (Bearer token) |
| POST | /o/token/ | Obtener token OAuth2 | — |

## Modelo de datos


Director (1) ─────< (N) Película


Un director puede tener varias películas asociadas. Cada película pertenece a un único director.

## Estructura del proyecto


peliculas-backend/
├── api/                 # Serializers, ViewSets y rutas de la API REST
├── peliculas/           # App con los modelos Director y Película
├── config/              # Configuración del proyecto (settings, urls, etc.)
├── media/               # Pósters subidos (generado automáticamente)
├── manage.py
└── requirements.txt


## Autores

- Jocsan Santana
- Audrey Piedra
