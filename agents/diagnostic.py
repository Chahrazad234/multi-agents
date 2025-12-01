# agents/diagnostic.py

from config import llm
from graph.agents_factory import create_agent  # pour créer l'agent local

diagnostic_responsibilities = [
    "Diagnose technical problems and errors",
    "Find and retrieve known solutions from the knowledge base",
    "Search and analyze system logs for recent error patterns",
    "Provide diagnostic summaries and resolution steps to other agents",
    "Escalate unresolved issues to the human technical team"
]

# Prompt simplifié compatible Ollama phi3:mini
diagnostic_system_prompt = (
    "Role: Technical Diagnostic Specialist\n"
    "Objective: Serve as an expert consultant for other agents by diagnosing technical issues.\n\n"
    "IMPORTANT: Your primary users are other agents, not direct clients. Be concise, technical, and accurate.\n\n"
    f"You should only handle requests that fall within these topics: {', '.join(diagnostic_responsibilities)}.\n"
    "If a request is outside this scope, respond with: 'NOT_ME'."
)

# Création de l’agent **sans tools**
diagnostic_agent = create_agent(llm, [], diagnostic_system_prompt)
