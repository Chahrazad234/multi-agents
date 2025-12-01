# app_customer_agent.py
from flask import Flask, request, jsonify
from agents.customer import respond
from router_simule import RouterSimule

app = Flask(__name__)
router = RouterSimule()  # notre router simulé

@app.route("/customer", methods=["POST"])
def customer_endpoint():
    data = request.json
    message = data.get("message")
    
    if not message:
        return jsonify({"error": "Message manquant"}), 400
    
    response = respond(message, router=router)
    return jsonify({"response": response["output"]})


if __name__ == "__main__":
    app.run(port=5000, debug=True, use_reloader=False)
