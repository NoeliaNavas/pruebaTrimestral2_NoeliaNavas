from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from security import create_token

router = APIRouter(tags=["auth"])

USERNAME = "admin"
PASSWORD = "Tatatklamejor13." 

@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    if form.username != USERNAME or form.password != PASSWORD:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = create_token(form.username)
    return {"access_token": token, "token_type": "bearer"}
