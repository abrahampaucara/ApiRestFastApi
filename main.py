from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from controllers import user_controller
from database import Base, engine, get_db
from auth import create_token, authenticate_user
import logging

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API REST Backend Evaluación", version="1.0")
logging.basicConfig(level=logging.INFO)

# Incluir routers
app.include_router(user_controller.router)

# Endpoint de login
@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Usuario o contraseña incorrecta")
    token = create_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}
