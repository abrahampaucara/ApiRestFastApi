from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from controllers import user_controller
from database import Base, engine
from auth import create_token

import logging

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API REST Backend Evaluación", version="1.0")
logging.basicConfig(level=logging.INFO)

# Incluir routers
app.include_router(user_controller.router)

# Endpoint de login
@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username == "admin" and form_data.password == "1234":
        token = create_token(form_data.username)
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=400, detail="Usuario o contraseña incorrecta")
