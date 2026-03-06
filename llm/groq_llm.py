from llm_interface import LLMInterface
from openai_client import OpenAI

class GroqLLM(LLMInterface):
    def __init__(self, api_key):
        self.openai = OpenAI(api_key)
    
    def generate_text(self, prompt, max_tokens=256):
        return self.openai.generate_text(prompt, max_tokens)
