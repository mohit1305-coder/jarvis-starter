
# Optional: plug in any LLM provider here.
# This placeholder shows where you'd call an API to get a smart answer.

import os

def ask_llm(prompt: str) -> str:
    """Return an answer string for the given prompt.
    Replace this stub with actual API calls (OpenAI, DeepSeek, etc.).
    """
    # Example shape (pseudo):
    # api_key = os.getenv("YOUR_API_KEY_ENV_NAME")
    # if not api_key:
    #     return "LLM not configured. Please set your API key."
    # Make your HTTP request here and return the model's text.
    return "LLM is not configured yet. Please connect an API in llm.py."
