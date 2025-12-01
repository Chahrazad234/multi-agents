from agents.diagnostic import diagnostic_agent

class Router:
    def __init__(self):
        self.diagnostic_agent = diagnostic_agent

    def send_to_agent(self, agent_name: str, message: str):
        if agent_name.lower() == "diagnostic":
            formatted_message = [{"role": "user", "content": message}]
            response = self.diagnostic_agent({"messages": formatted_message})
            return response
        else:
            return {"error": f"Agent {agent_name} non supporté."}

if __name__ == "__main__":
    router = Router()
    user_message = "Erreur 500 sur la page de login"
    response = router.send_to_agent("diagnostic", user_message)
    
    print("Réponse du Diagnostic Agent via Router :")
    print(response)
