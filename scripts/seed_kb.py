import sys
import os
import json

# Ajoute le dossier parent (racine du projet) au path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.chroma_client import ChromaClient

client = ChromaClient()

docs = [
    ("doc1", "Erreur 500 sur la page de login", {"solution": "Vérifier le serveur web et la base de données"}),
    ("doc2", "Timeout API paiement", {"solution": "Augmenter le timeout du client et vérifier la latence réseau"}),
    ("doc3", "Échec d’authentification OAuth", {"solution": "Resynchroniser l’horloge serveur et regénérer les secrets"}),
    ("doc4", "Erreur 404 API interne", {"solution": "Vérifier le endpoint et la configuration du serveur", "steps": json.dumps(["Check logs", "Check config"])}),
    ("doc5", "Timeout base de données", {"solution": "Optimiser les requêtes et vérifier la connexion", "steps": json.dumps(["Check DB logs", "Test connection"])}),
]

for _id, content, meta in docs:
    client.add_document(_id, content, meta)

print("Seed OK ✅")
