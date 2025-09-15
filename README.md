# Conexianet API

API de autenticación para el sistema Conexianet desarrollada con FastAPI.

## Configuración

### 1. Variables de entorno

Crea un archivo `.env` en la raíz del proyecto con la siguiente configuración:

```env
DATABASE_URL=postgresql://usuario:password@localhost/conexianet
SECRET_KEY=tu_clave_secreta_muy_segura_aqui_cambiala_por_una_real
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 2. Instalación de dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar la aplicación

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Documentación

Una vez que la aplicación esté ejecutándose, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **API Root**: http://localhost:8000/

## Endpoints

### Autenticación

- `POST /auth/register` - Registro de nuevos usuarios
- `POST /auth/login` - Login de usuarios existentes

## Estructura del proyecto

```
conexianet-back/
├── main.py                 # Aplicación principal de FastAPI
├── models.py              # Modelos de base de datos
├── schemas.py             # Esquemas de Pydantic
├── database.py            # Configuración de base de datos
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
└── auth/                 # Carpeta de autenticación
    ├── __init__.py       # Inicializador del paquete
    ├── auth.py           # Funciones de autenticación y JWT
    ├── register.py       # Endpoints de registro
    └── login.py          # Endpoints de login
```
