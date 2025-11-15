# ai_client.py
from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("API_KEY not found in environment (.env). Add API_KEY=\"...\"")

# configure once
genai.configure(api_key=API_KEY)

# pick a model that you listed as available (use one from your list_models output)
DEFAULT_MODEL = "models/gemini-2.5-flash"

class AIClient:
    def __init__(self, model_name: str = DEFAULT_MODEL):
        self.model_name = model_name
        # instantiate model object
        self.model = genai.GenerativeModel(self.model_name)

    def generate(self, prompt: str, max_tokens: int | None = None, temperature: float | None = None) -> str:
        """
        Generate text from prompt. Returns plain text.
        """
        # Build kwargs for generate_content if supported
        try:
            # many genai bindings accept generate_content(prompt) as in your earlier code
            response = self.model.generate_content(prompt)
            # response.text is what your earlier calls used
            return response.text
        except Exception as e:
            # bubble up a readable error
            raise RuntimeError(f"AI generation failed: {e}")
