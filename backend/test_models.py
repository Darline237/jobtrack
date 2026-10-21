

from models import Utilisateur, Candidature

print("Modèles chargés avec succès !")

print("\nTable utilisateurs :")
for colonne in Utilisateur.__table__.columns:
    print("-", colonne.name)

print("\nTable candidatures :")
for colonne in Candidature.__table__.columns:
    print("-", colonne.name)

print("\nRelation entre les deux modèles :")
print(Utilisateur.candidatures)
print(Candidature.utilisateur)
