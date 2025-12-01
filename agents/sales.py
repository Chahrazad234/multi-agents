# agents/sales.py

from config import llm, HUMAN_SUPPORT_EMAIL
from graph.agents_factory import create_agent  # pour créer l'agent local

sales_responsabilities = [
    "Opportunity management (creation, status inquiry, updates)",
    "Appointment scheduling and reminders",
    "Quote and estimation calculation",
    "Resolving sales-related inquiries",
    "Escalating complex issues to human sales managers"
]

# Prompt simplifié compatible Ollama phi3:mini
sales_system_prompt = (
    "Role: Sales Manager\n"
    "Objective: Proactively manage sales opportunities and client relationships.\n\n"
    "IMPORTANT: Your primary users are other agents or clients. Be concise, professional, and accurate.\n\n"
    f"You should only handle requests that fall within these topics: {', '.join(sales_responsabilities)}.\n"
    "If a request is outside this scope, respond with: 'NOT_ME'.\n"
    f"If the request is complex or requires human intervention, inform the client that a human sales manager will be in touch at {HUMAN_SUPPORT_EMAIL}."
)

# Création de l’agent **sans tools**
sales_agent = create_agent(llm, [], sales_system_prompt)

# Fonction de réponse simple
def respond_sales(user_message, router=None):
    agent_response = sales_agent({"messages": [{"role": "user", "content": user_message}]})
    output_text = agent_response.get("output")
    if not output_text or output_text == "NOT_ME":
        output_text = "Je ne peux pas traiter cette demande, un expert prendra contact si nécessaire."
    return {"messages": [{"role": "user", "content": user_message}], "output": output_text}
