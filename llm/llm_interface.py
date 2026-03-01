from typing import List
from openai import OpenAI

class LLMInterface:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.openai = OpenAI(api_key)

    def generate_text(self, prompt: str, max_tokens: int = 256) -> str:
        response = self.openai.Completion.create(model="text-davinci-003", prompt=prompt, max_tokens=max_tokens)
        return response.choices[0].text