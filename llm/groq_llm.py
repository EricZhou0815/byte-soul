import os
import openai
from llm_interface import LLMInterface

class GroqLLM(LLMInterface):
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL", "llama3-8b-8192")
        openai.api_key = self.api_key
        openai.api_base = "https://api.groq.com/openai/v1"
        openai.api_version = "2024-05-31"

    def generate_text(self, prompt, max_tokens=256):
        response = openai.Completion.create(
            model=self.model,
            prompt=prompt,
            max_tokens=max_tokens,
        )
        return response.choices[0].text