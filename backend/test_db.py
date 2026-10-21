from sqlalchemy import text
from database import engine

try:
    with engine.connect() as connection:
        resultat = connection.execute(text("SELECT DATABASE()"))
        print("Connexion réussie !")
        print("Base utilisée :", resultat.scalar())

except Exception as erreur:
    print("Erreur de connexion :", erreur)
