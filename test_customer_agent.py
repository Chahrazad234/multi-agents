from agents.customer import respond

# Messages de test
test_messages = [
    "Je veux un remboursement",
    "Comment changer mon mot de passe ?",
    "Mon compte est bloqué",
    "Problème technique avec l'application"
]

for msg in test_messages:
    response = respond(msg)
    print(f"Message client : {msg}")
    print(f"Réponse agent : {response['output']}\n")
