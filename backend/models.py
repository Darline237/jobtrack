
# deux façons de déclarer les colonnes avec SQLAlchemy; on a utilisé la syntaxe moderne SQLAlchemy 2
from datetime import date, datetime

from sqlalchemy import (
    Integer,
    String,
    TIMESTAMP,
    Date,
    Text,
    ForeignKey
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship, Mapped, mapped_column

from database import Base


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    nom: Mapped[str] = mapped_column(String(100), nullable=False)

    email: Mapped[str] = mapped_column(
        String(191),
        unique=True,
        nullable=False
    )

    mot_de_passe: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        server_default=func.current_timestamp()
    )

    candidatures: Mapped[list["Candidature"]] = relationship(
        "Candidature",
        back_populates="utilisateur"
    )


class Candidature(Base):
    __tablename__ = "candidatures"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    utilisateur_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("utilisateurs.id", ondelete="CASCADE"),
        nullable=False
    )

    entreprise: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    poste: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    lieu: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    type_contrat: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    date_candidature: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    statut: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="En attente"
    )

    lien_offre: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        server_default=func.current_timestamp()
    )

    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp()
    )

    utilisateur: Mapped["Utilisateur"] = relationship(
        "Utilisateur",
        back_populates="candidatures"
    )
