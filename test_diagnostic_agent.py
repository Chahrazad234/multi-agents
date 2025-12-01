# test_diagnostic_agent.py
from agents.diagnostic import diagnostic_agent

if __name__ == "__main__":
    query = "Erreur 500 sur la page de login"

    # Ton agent attend un champ "messages"
    response = diagnostic_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    print("\n===== Résultat Diagnostic Agent =====")
    print(response)
