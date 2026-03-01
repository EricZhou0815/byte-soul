import os
import openai
openai.api_key = os.getenv("OPENAI_API_KEY")

class OpenAI_LLM:
    def __init__(self, model_name):
        self.model_name = model_name

    def get_completion(self, prompt, max_tokens=1024):
        response = openai.Completion.create(
            engine=self.model_name,
            prompt=prompt,
            max_tokens=max_tokens,
        )
        return response.choices[0].text
