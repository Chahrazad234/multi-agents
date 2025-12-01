# diagnostic_agent_chromadb_test.py
"""
Test complet du Diagnostic Agent avec ChromaDB.

Fonctionnalités testées :
1. Envoi d'une requête au Diagnostic Agent
2. Ajout du diagnostic dans ChromaDB
3. Vérification du stockage
4. Recherche par similarité

Auteur : Chahrazad Moumoud
"""

from agents.diagnostic import diagnostic_agent
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
import uuid

if __name__ == "__main__":
    # ------------------------------
    # Étape 1 : Envoyer une requête au Diagnostic Agent
    # ------------------------------
    query = "Erreur 500 sur la page de login"
    response = diagnostic_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    print("\n===== Résultat Diagnostic Agent =====")
    print(response)

    # ------------------------------
    # Étape 2 : Connexion à ChromaDB
    # ------------------------------
    embed_fn = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    client = chromadb.HttpClient(host="127.0.0.1", port=8000)
    collection = client.get_or_create_collection(name="diagnostics", embedding_function=embed_fn)

    # ------------------------------
    # Étape 3 : Ajouter le diagnostic dans ChromaDB
    # ------------------------------
    diag_id = "diag-" + uuid.uuid4().hex
    content_to_store = response.get('output', query)  # Utilise la sortie de l'agent ou le query
    collection.add(
        ids=[diag_id],
        documents=[content_to_store],
        metadatas=[{"source": "agent", "query": query}]
    )
    print(f"\n✅ Diagnostic ajouté dans ChromaDB avec id={diag_id}")

    # ------------------------------
    # Étape 4 : Vérifier que le diagnostic est stocké
    # ------------------------------
    stored = collection.get(ids=[diag_id])
    print("\n📂 Diagnostic récupéré depuis ChromaDB :")
    print(stored)

    # ------------------------------
    # Étape 5 : Tester la recherche par similarité
    # ------------------------------
    search_query = "problème page login"
    results = collection.query(
        query_texts=[search_query],
        n_results=1,
        include=["documents", "metadatas", "distances"]
    )
    print("\n🔍 Résultat de la recherche par similarité :")
    print(results)

    print("\n✅ Test complet terminé avec succès !")
