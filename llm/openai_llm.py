import os
import openai
from llm_interface import LLM

class OpenAI_LLM(LLM):
    def __init__(self):
        self.organization = os.getenv("OPENAI_ORG")
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL")
        openai.api_key = self.api_key
        openai.organization = self.organization
    
    def get_completion(self, prompt, max_tokens=1024):
        response = openai.Completion.create(
            model=self.model,
            prompt=prompt,
            max_tokens=max_tokens,
        )
        return response.choices[0].text
