from event_types import EventType
from dispatcher.event_dispatcher import EventDispatcher
from graph.graph_builder import build_graph

# Construire le graph
graph = build_graph()

# Créer le dispatcher
dispatcher = EventDispatcher(graph)

# Tester un événement
payload = {"message": "Hello from WhatsApp"}
response = dispatcher.dispatch(EventType.CUSTOMER_WHATSAPP_MESSAGE, payload)

print(response)
