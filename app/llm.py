
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_cohere import ChatCohere


# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


def create_llm():

    # Get Cohere API key
    api_key = os.getenv("COHERE_API_KEY")

    if not api_key:
        raise ValueError("COHERE_API_KEY not found in .env file")

    # Initialize Cohere Chat Model
    llm = ChatCohere(
        model="command-a-03-2025",
        cohere_api_key=api_key,
        temperature=0.3
    )

    return llm
