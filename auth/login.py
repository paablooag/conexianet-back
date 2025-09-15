from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas
from auth.auth import verify_password, create_access_token
from datetime import timedelta

# Router para las rutas de login
router = APIRouter(prefix="", tags=["autenticación"])

# Dependencia para la BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Login de usuario
@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    """
    Autentica un usuario y retorna un token de acceso.
    
    - **username**: Nombre de usuario
    - **password**: Contraseña del usuario
    
    Retorna un token JWT que debe usarse en las cabeceras de las peticiones autenticadas.
    El token expira en 30 minutos por defecto.
    """
    # Buscar usuario en la base de datos
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    
    # Verificar credenciales
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=401, 
            detail="Credenciales inválidas",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Crear token de acceso
    access_token_expires = timedelta(minutes=30)
    token = create_access_token(
        data={"sub": db_user.username}, 
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": token, 
        "token_type": "bearer",
        "expires_in": 1800  # 30 minutos en segundos
    }
