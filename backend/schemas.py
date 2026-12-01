from datetime import date
from pydantic import BaseModel


class CandidatureCreate(BaseModel):
    entreprise: str
    poste: str
    lieu: str | None = None
    type_contrat: str | None = None
    date_candidature: date
    statut: str = "En attente"
    lien_offre: str | None = None
    notes: str | None = None
    
class CandidatureUpdate(BaseModel):
    entreprise: str | None = None
    poste: str | None = None
    lieu: str | None = None
    type_contrat: str | None = None
    date_candidature: date | None = None
    statut: str | None = None
    lien_offre: str | None = None
    notes: str | None = None
    
class CandidatureResponse(BaseModel):
    id: int
    utilisateur_id: int
    entreprise: str
    poste: str
    lieu: str | None
    type_contrat: str | None
    date_candidature: date
    statut: str
    lien_offre: str | None
    notes: str | None

    model_config = {
        "from_attributes": True
    }