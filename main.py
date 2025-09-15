from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine
import models
from auth.register import router as register_router
from auth.login import router as login_router

# Crear tablas
models.Base.metadata.create_all(bind=engine)

# Crear aplicación FastAPI con configuración de documentación
app = FastAPI(
    title="Conexianet API",
    description="API para el sistema de autenticación de Conexianet",
    version="1.0.0",
    docs_url="/docs",  # Documentación Swagger en /docs
    redoc_url="/redoc",  # Documentación ReDoc en /redoc
    openapi_url="/openapi.json"  # Esquema OpenAPI en /openapi.json
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # URL del frontend
    allow_credentials=True,
    allow_methods=["*"],  # Permitir todos los métodos HTTP
    allow_headers=["*"],  # Permitir todos los headers
)

# Incluir routers
app.include_router(register_router)
app.include_router(login_router)

# Ruta raíz
@app.get("/")
def read_root():
    """
    Ruta raíz de la API.
    
    Retorna información básica sobre la API y enlaces a la documentación.
    """
    return {
        "message": "¡Bienvenido a Conexianet API!",
        "version": "1.0.0",
        "documentation": {
            "swagger": "/docs",
            "redoc": "/redoc"
        },
        "endpoints": {
            "register": "/register",
            "login": "/login"
        }
    }
