from config import llm

# Test simple
response = llm.predict("Bonjour, peux-tu me répondre ?")
print("Réponse du modèle :", response)