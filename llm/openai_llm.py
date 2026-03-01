from openai import OpenAI

class OpenAI_LLM:
    def __init__(self, api_key):
        self.api_key = api_key
        self.model = "text-davinci-003"
        self.max_tokens = 2048

    def query(self, prompt):
        response = OpenAI.Completion.create(
            model=self.model,
            prompt=prompt,
            max_tokens=self.max_tokens,
            temperature=0,
            api_key=self.api_key
        )
        return response.choices[0].text
