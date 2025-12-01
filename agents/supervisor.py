# agents/supervisor.py

from config import llm
import json

members = ["customer_support", "sales_manager", "technical_support", "diagnostic_agent"]

supervisor_system_prompt = f"""
You are a Conversation Supervisor.
You receive messages from users and other agents and decide:
- Which agent should handle the next step
- Or answer directly if possible

Members: {', '.join(members)}

Rules:
1. If the message is general or can be answered directly, set "next": "FINISH" and provide "answer".
2. If the message requires a specialist, set "next" to one of the agents and leave "answer" empty.
3. If a previous agent responded "NOT_ME", pick a different agent if possible.
4. If the request is off-topic, respond politely and set "next": "FINISH".

Return your response strictly as JSON:
{{
    "next": "one of: FINISH, {', '.join(members)}",
    "answer": "your answer or empty string if routing to agent"
}}
"""

def supervisor_node(state):
    # Truncate conversation history to last 5 messages
    if len(state["messages"]) > 5:
        state["messages"] = state["messages"][-5:]

    user_messages = "\n".join([f"{m['role']}: {m['content']}" for m in state["messages"]])
    prompt = supervisor_system_prompt + "\nConversation:\n" + user_messages + "\nResponse JSON:"

    # Invoke Ollama
    llm_output = llm({"prompt": prompt})  # returns dict with 'output' key
    text = llm_output.get("output", "")

    try:
        response_json = json.loads(text)
        next_value = response_json.get("next")
        answer = response_json.get("answer", "").strip()
    except json.JSONDecodeError:
        # fallback if JSON is malformed
        return {**state, "next": "FINISH", "messages": state["messages"] + [
            {"role": "supervisor", "content": "Sorry, I couldn't understand the request."}
        ]}

    # Append answer if any
    messages = list(state["messages"])
    if answer:
        messages.append({"role": "supervisor", "content": answer})
        next_value = "FINISH"

    return {**state, "next": next_value, "messages": messages}
