from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal
import models


app = FastAPI()


def obtenir_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@app.get("/")
def home():
    return {"message": "Bienvenue sur JobTrack !"}


@app.post("/test")
def test_post():
    return{"message": "Tu viens d'envoyer une requête POST !"}

class Utilisateur(BaseModel):
    nom: str
    email: str


@app.post("/utilisateurs")
def creer_utilisateur(utilisateur: Utilisateur):
    return{
        "message":"Utilisateur recu avec succes !",
        "nom": utilisateur.nom,
        "email": utilisateur.email
    }