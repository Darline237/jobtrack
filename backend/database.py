from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Adresse de connexion à MySQL
DATABASE_URL = "mysql+pymysql://root:@localhost:3306/jobtrack_db"

# Création du moteur de connexion
engine = create_engine(DATABASE_URL, echo=True)

# Création des sessions de base de données
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Classe de base pour nos futurs modèles
Base = declarative_base()
