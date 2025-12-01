# check_diagnostic_collection.py
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
import uuid

# 1️⃣ Connexion au serveur ChromaDB
client = chromadb.HttpClient(host="localhost", port=8000)

# 2️⃣ Créer ou récupérer la collection "diagnostic_agent"
embed_fn = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection(name="diagnostic_agent", embedding_function=embed_fn)

# 3️⃣ Ajouter un diagnostic test
diag_id = "diag-" + uuid.uuid4().hex
diagnostic_text = "Erreur 500 sur la page de login"
collection.add(
    ids=[diag_id],
    documents=[diagnostic_text],
    metadatas=[{"source": "test", "query": diagnostic_text}]
)

print(f"✅ Diagnostic ajouté avec l'id {diag_id}")

# 4️⃣ Vérifier que le diagnostic est récupérable
stored = collection.get(ids=[diag_id])
print("📂 Diagnostic récupéré depuis ChromaDB :")
print(stored)
