# graph_builder.py
from langchain_core.messages import BaseMessage
from typing import Sequence, TypedDict
from agents.sales import sales_agent
from agents.customer import customer_agent
from agents.tech_support import tech_support_agent
from agents.supervisor import supervisor_node 
from agents.diagnostic import diagnostic_agent
from graph.agents_factory import agent_node
import functools

class AgentState(TypedDict):
    messages: Sequence[BaseMessage]
    next: str

class DummyGraph:
    """
    Graphe minimal pour remplacer LangGraph.
    Chaque 'node' est juste appelé et retourne le state.
    """
    def __init__(self):
        self.nodes = {
            "supervisor": supervisor_node,
            "customer_support": functools.partial(agent_node, agent=customer_agent, name="customer_support"),
            "sales_manager": functools.partial(agent_node, agent=sales_agent, name="sales_manager"),
            "technical_support": functools.partial(agent_node, agent=tech_support_agent, name="technical_support"),
            "diagnostic_agent": functools.partial(agent_node, agent=diagnostic_agent, name="diagnostic_agent"),
        }
        self.entry_point = "supervisor"

    def invoke(self, input_data, config=None):
        # Appelle simplement le node d'entrée
        current_node_name = self.entry_point
        while current_node_name != "END":
            node_fn = self.nodes.get(current_node_name)
            if node_fn is None:
                break
            # Appel du node avec le state
            state = node_fn(input_data)
            # Détermine le prochain node
            current_node_name = state.get("next", "END")
        return state

def build_graph() -> DummyGraph:
    return DummyGraph()
