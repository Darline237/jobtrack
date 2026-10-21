from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.sql import func
from database import Base
from sqlalchemy import Date, Text, ForeignKey
from sqlalchemy.orm import relationship


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(191), unique=True, nullable=False)
    mot_de_passe = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    candidatures = relationship("Candidature", back_populates="utilisateur")






class Candidature(Base):
    __tablename__ = "candidatures"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    utilisateur_id = Column(
        Integer,
        ForeignKey("utilisateurs.id", ondelete="CASCADE"),
        nullable=False
    )

    entreprise = Column(String(150), nullable=False)
    poste = Column(String(150), nullable=False)
    lieu = Column(String(150), nullable=True)
    type_contrat = Column(String(50), nullable=True)
    date_candidature = Column(Date, nullable=False)
    statut = Column(
        String(20),
        nullable=False,
        default="En attente"
    )
    lien_offre = Column(String(500), nullable=True)
    notes = Column(Text, nullable=True)

    created_at = Column(
        TIMESTAMP,
        server_default=func.current_timestamp()
    )

    updated_at = Column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp()
    )

    utilisateur = relationship("Utilisateur", back_populates="candidatures")
