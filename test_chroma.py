from services.chroma_client import ChromaClient

client = ChromaClient()

# Ajouter un document dans Chroma
client.add_document(
    doc_id="doc1",
    content="Erreur 500 sur la page de login",
    metadata={"solution": "Vérifier le serveur web et la base de données"}
)

# Rechercher une solution
results = client.query("Problème de connexion sur login")
print(results)
