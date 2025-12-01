from flask import Flask, request, jsonify
from dispatcher.event_dispatcher import EventDispatcher
from graph.graph_builder import build_graph
from event_types import EventType

# Hack pour corriger le problème sans toucher supervisor.py
from agents.tech_support import tech_support_responsibilities as tech_support_responsability

app = Flask(__name__)
graph = build_graph()
dispatcher = EventDispatcher(graph)


@app.route("/incoming", methods=["POST"])
def incoming_message():
    try:
        data = request.json
        print("📩 Données reçues :", data)  # Debug côté serveur

        if not data:
            return jsonify({"error": "Aucune donnée reçue"}), 400

        text = data.get("text")
        client_id = data.get("from")

        if not text or not client_id:
            return jsonify({"error": "Champs 'text' ou 'from' manquants"}), 400

        payload = {
            "message": text,
            "client_id": client_id
        }

        # Dispatcher l’événement
        response = dispatcher.dispatch(EventType.CUSTOMER_WHATSAPP_MESSAGE, payload)
        print("✅ Réponse du dispatcher :", response)  # Debug

        # Transformer la réponse en JSON
        if isinstance(response, list):
            response_serializable = [
                {"content": getattr(msg, "content", str(msg)), "type": type(msg).__name__}
                for msg in response
            ]
        else:
            response_serializable = {
                "content": getattr(response, "content", str(response)),
                "type": type(response).__name__
            }

        print("📤 Réponse envoyée au client :", response_serializable)
        return jsonify(response_serializable)

    except Exception as e:
        print("❌ Erreur serveur :", str(e))  # Debug erreur dans la console
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
