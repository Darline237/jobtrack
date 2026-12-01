import os
import jwt
from datetime import datetime, timedelta, timezone

from dotenv import load_dotenv
from fastapi.security import HTTPBearer
from fastapi import Depends, HTTPException, status

# Charger les variables du fichier .env
load_dotenv()

# Récupérer la clé secrète
def obtenir_cle_secrete() -> str:
    cle = os.getenv("SECRET_KEY")

    if cle is None:
        raise ValueError("La variable SECRET_KEY est absente du fichier .env")

    return cle


SECRET_KEY = obtenir_cle_secrete()
# Algorithme de signature
ALGORITHM = "HS256"

# Durée de validité du token
ACCESS_TOKEN_EXPIRE_MINUTES = 30

bearer_scheme = HTTPBearer()

def creer_access_token(data: dict):
    donnees_a_encoder = data.copy()

    date_expiration = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    donnees_a_encoder.update({
        "exp": date_expiration
    })

    token = jwt.encode(
        donnees_a_encoder,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def verifier_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except jwt.ExpiredSignatureError:
        return None

    except jwt.InvalidTokenError:
        return None
    
    
def obtenir_utilisateur_connecte(
    credentials = Depends(bearer_scheme)
):
    token = credentials.credentials

    payload = verifier_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide ou expiré.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    utilisateur_id = payload.get("sub")

    if utilisateur_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return utilisateur_id