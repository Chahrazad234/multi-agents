# services/chroma_client.py
import chromadb
from openai import OpenAI
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class ChromaClient:
    def __init__(self):
        # Connexion à ton serveur Chroma
        self.client = chromadb.HttpClient(
            host=os.getenv("CHROMA_DB_URL", "http://localhost:8000")
        )

        # Collection (base de connaissance)
        self.collection = self.client.get_or_create_collection(
            name=os.getenv("CHROMA_COLLECTION", "acteva_kb")
        )

        # Modèle OpenAI pour embeddings
        self.embedding_model = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def embed(self, text: str):
        """Créer un embedding avec OpenAI"""
        response = self.embedding_model.embeddings.create(
            model="text-embedding-3-small",  # modèle rapide et peu coûteux
            input=text
        )
        return response.data[0].embedding

    def add_document(self, doc_id: str, content: str, metadata: dict = None):
        """Ajouter un document dans Chroma"""
        embedding = self.embed(content)
        self.collection.add(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[content],
            metadatas=[metadata or {}]
        )

    def query(self, query_text: str, top_k: int = 5):
        """Rechercher les documents les plus proches"""
        query_vector = self.embed(query_text)
        results = self.collection.query(
            query_embeddings=[query_vector],
            n_results=top_k
        )
        return results
