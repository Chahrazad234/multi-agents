# agents/customer.py
from config import llm

# Définition des prompts du Customer Agent
customer_system_prompt = (
    "Role: Customer Support Agent\n"
    "Objective: Assist clients with customer service issues.\n\n"
    "You can respond directly to common requests like:\n"
    "- Refund requests\n"
    "- Password change instructions\n"
    "- Account status inquiries\n\n"
    "If a request is technical or outside customer support scope, respond politely or escalate to the Diagnostic Agent.\n\n"
    "Be polite, clear, and professional."
)

# Définir les mots-clés simples et complexes
SIMPLE_KEYWORDS = ["remboursement", "mot de passe", "bonjour", "salut", "hello"]
COMPLEX_KEYWORDS = ["erreur", "bug", "connexion échouée", "serveur", "login", "problème technique"]

def handle_simple_request(user_message):
    msg = user_message.lower()
    if "remboursement" in msg:
        return "Votre demande de remboursement a été reçue et sera traitée sous 3 à 5 jours ouvrés."
    elif "changer mon mot de passe" in msg or "mot de passe" in msg:
        return "Pour changer votre mot de passe, allez dans votre profil -> sécurité -> changer le mot de passe."
    elif any(greet in msg for greet in ["bonjour", "salut", "hello"]):
        return "Bonjour ! Je suis votre assistant client, comment puis-je vous aider ?"
    return None

def respond(user_message, router=None):
    """
    Fonction principale pour répondre aux messages clients.
    - Utilise des réponses simples pour les requêtes courantes
    - Envoie au Diagnostic Agent si la requête est complexe
    - Sinon, utilise llm pour générer une réponse
    """
    # 1️⃣ Vérifier si c’est une requête simple
    simple_response = handle_simple_request(user_message)
    if simple_response:
        return {"messages": [{"role": "user", "content": user_message}], "output": simple_response}

    # 2️⃣ Vérifier si c’est une requête complexe
    if any(word in user_message.lower() for word in COMPLEX_KEYWORDS) and router:
        diag_response = router.send_to_agent("diagnostic", user_message)
        if diag_response["output"] == "NOT_ME":
            return {
                "messages": [{"role": "user", "content": user_message}],
                "output": "Je ne suis pas sûr de la réponse exacte, mais je peux vous aider avec vos questions générales ou vous rediriger vers un expert."
            }
        return {"messages": [{"role": "user", "content": user_message}], "output": diag_response["output"]}

    # 3️⃣ Utiliser llm directement pour générer une réponse
    response = llm.predict(f"{customer_system_prompt}\nUser: {user_message}\nAgent:")
    if not response:
        response = "Bonjour ! Je suis votre assistant client, comment puis-je vous aider ?"

    return {"messages": [{"role": "user", "content": user_message}], "output": response}


from graph.agents_factory import create_agent
from tools.customer_tools import customer_tool_list  # Assure-toi d’avoir ce fichier/liste

# Création de l’agent Customer Support
customer_agent = create_agent(llm, customer_tool_list, customer_system_prompt)

