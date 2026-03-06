from llm.llm_interface import LLMInterface
import openai

class OpenAI(LLMInterface):
    def generate_text(self, prompt, max_tokens=256):
        response = openai.Completion.create(
            engine="text-davinci-002",
            prompt=prompt,
            max_tokens=max_tokens
        )
        return response.choices[0].text