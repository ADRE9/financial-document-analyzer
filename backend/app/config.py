import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# LLM Configuration - Placeholder for now
# You can implement your preferred LLM here (OpenAI, Ollama, etc.)
def get_llm():
    """Initialize and return the LLM instance"""
    # TODO: Implement your preferred LLM here
    # For example:
    # from langchain_openai import ChatOpenAI
    # return ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    pass

# Initialize LLM - Set to None for now
llm = None

# Other configuration
DATA_DIR = "data"
OUTPUTS_DIR = "outputs"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = [".pdf", ".txt", ".docx"]