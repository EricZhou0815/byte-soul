from abc import ABC, abstractmethod
from openai import OpenAI

class GroqLLM(OpenAI):
    def __init__(self, api_key):
        super().__init__(api_key)
        self.model = "groq"

    def generate_text(self, prompt, max_tokens=256):
        return self.get_completion(prompt, max_tokens)