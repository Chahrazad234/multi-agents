from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from config import LANGCHAIN_PROJECT

def create_agent(llm: ChatOpenAI, tools: list, system_prompt: str):
    """Crée un agent standard basé sur LLM + tools + prompt"""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            MessagesPlaceholder(variable_name="messages"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ]
    )
    agent = create_openai_tools_agent(llm, tools, prompt)
    executor = AgentExecutor(agent=agent, tools=tools)
    return executor

def agent_node(state, agent, name):
    """Exécute un agent standard"""
    result = agent.invoke(state)
    output = result.get("output")
    if not isinstance(output, str):
        output = "Sorry, I couldn’t generate a response."
    
    messages = list(state["messages"]) + [HumanMessage(content=output, name=name)]

    if output == "NOT_ME":
        return {**state, "messages": messages, "next": "supervisor"}  # renvoie vers Supervisor

    return {**state, "messages": messages, "next": "FINISH"}

# 🔹 Wrapper pour le Supervisor avec import local pour éviter le circular import
def supervisor_node_wrapper(state):
    from agents.supervisor import supervisor_node  # import local ici
    return supervisor_node(state)
