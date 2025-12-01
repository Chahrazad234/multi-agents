# tracing.py
from dotenv import load_dotenv
import os
from langfuse import Langfuse
from langfuse.decorators import traceable
from langchain.callbacks.tracers import LangChainTracer
from langchain_core.tracers import ConsoleCallbackHandler
from langchain_core.callbacks import CallbackManager

load_dotenv()

def get_callback_manager():
    # Création du client LangFuse en mode local (sans API key)
    langfuse_client = LangFuseClient()  # configuration par défaut pour Ollama

    tracer = LangChainTracer(
        project_name=os.getenv("LANGFUSE_PROJECT"),  # nom du projet depuis .env
        client=langfuse_client
    )

    console = ConsoleCallbackHandler()

    return CallbackManager([tracer, console])
