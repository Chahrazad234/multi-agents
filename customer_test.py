# customer_test.py
from agents.customer import customer_agent
from router import Router

# Crée le router et connecte le Diagnostic Agent
router = Router()

# Simulateur de requêtes clients
requests = [
    "Quand sera traité ma demande de remboursement ?",
    "Erreur 500 sur la page de login",
    "Comment changer mon mot de passe ?",
    "Timeout API paiement"
]

class CustomerSimulator:
    def __init__(self, agent, router):
        self.agent = agent
        self.router = router

    def send_request(self, message: str):
        # Formater le message pour l'agent
        formatted_message = {"messages": [{"role": "user", "content": message}]}

        # Envoyer au Customer Agent
        customer_response = self.agent.invoke(formatted_message)  # renvoie un dict avec 'messages' et 'output'
        output_text = customer_response.get("output") if customer_response else None

        print("\n--- Customer Agent Response ---")
        print(customer_response)
        print("---------------------------------")

        # Si le message n'est pas du Customer Support, envoyer au Diagnostic Agent via le router
        if output_text == "NOT_ME":
            diagnostic_response = self.router.send_to_agent("diagnostic", message)
            print("\n--- Diagnostic Agent Response ---")
            print(diagnostic_response)
            print("---------------------------------")

# Créer le simulateur
simulator = CustomerSimulator(customer_agent, router)

# Envoyer toutes les requêtes
for r in requests:
    simulator.send_request(r)
