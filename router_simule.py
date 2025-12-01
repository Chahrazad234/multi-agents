# router_simule.py
from agents.diagnostic import diagnostic_agent
from agents.customer import respond as respond_customer
from agents.sales import respond_sales
from agents.tech_support import respond_tech
from agents.supervisor import supervisor_node  # ✅ import ajouté

class RouterSimule:
    def send_to_agent(self, agent_name, message):
        if agent_name == "diagnostic":
            response = diagnostic_agent({
                "messages": [{"role": "user", "content": message}]
            })
            return {"output": response.get("output", "Pas de réponse générée par Diagnostic Agent")}

        elif agent_name == "customer":
            response = respond_customer(message, router=self)
            return {"output": response.get("output", "Pas de réponse générée par Customer Agent")}

        elif agent_name == "sales":
            response = respond_sales(message, router=self)
            return {"output": response.get("output", "Pas de réponse générée par Sales Agent")}

        elif agent_name == "tech_support":
            response = respond_tech(message, router=self)
            return {"output": response.get("output", "Pas de réponse générée par Tech Support Agent")}

        elif agent_name == "supervisor":  # ✅ nouveau cas
            response = supervisor_node_wrapper({
                "messages": [{"role": "user", "content": message}]
            })
            return {"output": response.get("output", "Pas de réponse générée par Supervisor Agent")}

        return {"output": f"Agent {agent_name} non reconnu"}
