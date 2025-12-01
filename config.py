# Global config: API keys, env vars, etc.
from dotenv import load_dotenv
load_dotenv()  # Assure-toi que c'est au tout début
import os
from langchain_ollama import ChatOllama  # <-- Utilisation du modèle local gratuit

# LLM: modèle local Ollama (phi3:mini)
llm = ChatOllama(model="phi3:mini", temperature=0)

# Base de données
DATABASE_URL = os.getenv("DATABASE_URL")

# Langchain / Langgraph
LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")
LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT")
LANGCHAIN_TRACING_V2 = os.getenv('LANGCHAIN_TRACING_V2')
LANGCHAIN_ENDPOINT = os.getenv("LANGCHAIN_ENDPOINT")

# Email SMTP
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

# CRM API configuration
CRM_API_BASE_URL = os.getenv('CRM_API_URL')
CRM_API_KEY = os.getenv('CRM_API_KEY')

# Chroma DB et fichiers de logs
CHROMA_DB_URL = os.getenv('CHROMA_DB_URL')
LOG_AGGREGATION_API_URL = os.getenv('LOG_AGGREGATION_API_URL')

# Human support email
HUMAN_SUPPORT_EMAIL = os.getenv('HUMAN_SUPPORT_EMAIL')
ENGINEERING_TEAM_EMAIL = os.getenv('ENGINEERING_TEAM_EMAIL')
