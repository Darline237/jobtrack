from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pwdlib import PasswordHash

from database import SessionLocal
import models

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

password_hash = PasswordHash.recommended()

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
    mot_de_passe: str


@app.post("/utilisateurs")
def creer_utilisateur(
    utilisateur: Utilisateur,
    db: Session = Depends(obtenir_db)
):
    mot_de_passe_hache = password_hash.hash(
        utilisateur.mot_de_passe
    )

    nouvel_utilisateur = models.Utilisateur(
        nom=utilisateur.nom,
        email=utilisateur.email,
        mot_de_passe=mot_de_passe_hache
    )


    db.add(nouvel_utilisateur)

    try:
        db.commit()
        db.refresh(nouvel_utilisateur)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cette adresse e-mail est déjà utilisée."
        )

    return {
        "message": "Utilisateur créé avec succès !",
        "id": nouvel_utilisateur.id,
        "nom": nouvel_utilisateur.nom,
        "email": nouvel_utilisateur.email
    }