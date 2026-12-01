from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pwdlib import PasswordHash

from database import SessionLocal
import models

from fastapi.middleware.cors import CORSMiddleware
from security import creer_access_token
from security import obtenir_utilisateur_connecte
import schemas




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

class Connexion(BaseModel):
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
    
@app.post("/login")
def connecter_utilisateur(
    connexion: Connexion,
    db: Session = Depends(obtenir_db)
):
    # 1. Rechercher l'utilisateur par son email
    utilisateur = db.query(models.Utilisateur).filter(
        models.Utilisateur.email == connexion.email
    ).first()

    # 2. Vérifier si l'utilisateur existe
    if not utilisateur:
        raise HTTPException(
            status_code=401,
            detail="Email ou mot de passe incorrect."
        )

    # 3. Vérifier le mot de passe
    
    mot_de_passe_valide = password_hash.verify(
        connexion.mot_de_passe,
        utilisateur.mot_de_passe
)

    if not mot_de_passe_valide:
        raise HTTPException(
            status_code=401,
            detail="Email ou mot de passe incorrect."
        )
    
    
    # 4. Créer le token JWT
    access_token = creer_access_token({
    "sub": str(utilisateur.id)
  })
    

    # 5. Retourner les informations de l'utilisateur
    return {
        "message": "Connexion réussie !",
        "access_token": access_token,
        "token_type": "bearer",
        "id": utilisateur.id,
        "nom": utilisateur.nom,
        "email": utilisateur.email
    }
    
    
@app.get("/profil")
def obtenir_profil(
    utilisateur_id: str = Depends(obtenir_utilisateur_connecte)
):
    return {
        "message": "Vous êtes authentifié !",
        "utilisateur_id": utilisateur_id
    }
    
@app.post(
    "/candidatures",
    response_model=schemas.CandidatureResponse
)
def creer_candidature(
    candidature: schemas.CandidatureCreate,
    db: Session = Depends(obtenir_db),
    utilisateur_id: str = Depends(obtenir_utilisateur_connecte)
):
    nouvelle_candidature = models.Candidature(
        **candidature.model_dump(),
        utilisateur_id=int(utilisateur_id)
    )

    db.add(nouvelle_candidature)
    db.commit()
    db.refresh(nouvelle_candidature)

    return nouvelle_candidature


@app.get(
    "/candidatures",
    response_model=list[schemas.CandidatureResponse]
)
def obtenir_candidatures(
    db: Session = Depends(obtenir_db),
    utilisateur_id: str = Depends(obtenir_utilisateur_connecte)
):
    candidatures = db.query(models.Candidature).filter(
        models.Candidature.utilisateur_id == int(utilisateur_id)
    ).all()

    return candidatures


@app.put(
    "/candidatures/{candidature_id}",
    response_model=schemas.CandidatureResponse
)
def modifier_candidature(
    candidature_id: int,
    donnees: schemas.CandidatureUpdate,
    db: Session = Depends(obtenir_db),
    utilisateur_id: str = Depends(obtenir_utilisateur_connecte)
):
    candidature = db.query(models.Candidature).filter(
        models.Candidature.id == candidature_id,
        models.Candidature.utilisateur_id == int(utilisateur_id)
    ).first()

    if candidature is None:
        raise HTTPException(
            status_code=404,
            detail="Candidature introuvable."
        )

    modifications = donnees.model_dump(exclude_unset=True)

    for champ, valeur in modifications.items():
        setattr(candidature, champ, valeur)

    db.commit()
    db.refresh(candidature)

    return candidature


@app.delete("/candidatures/{candidature_id}")
def supprimer_candidature(
    candidature_id: int,
    db: Session = Depends(obtenir_db),
    utilisateur_id: str = Depends(obtenir_utilisateur_connecte)
):
    candidature = db.query(models.Candidature).filter(
        models.Candidature.id == candidature_id,
        models.Candidature.utilisateur_id == int(utilisateur_id)
    ).first()

    if candidature is None:
        raise HTTPException(
            status_code=404,
            detail="Candidature introuvable."
        )

    db.delete(candidature)
    db.commit()

    return {
        "message": "Candidature supprimée avec succès !"
    }