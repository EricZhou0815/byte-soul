from reflection.reflection_interface import ReflectionInterface

class Reflection(ReflectionInterface):
    def __init__(self, llm):
        self.llm = llm  # Injected LLMInterface

    def reflect_on_goal(self, goal_id: str, episodic_log: dict) -> list:
        """
        MVP: simple reflection - create a lesson indicating the goal was executed.
        Later: use LLM to analyze steps, results, and suggest improvements.
        """
        return [{"lesson": f"Executed goal {goal_id} using tools: {[s['tool'] for s in episodic_log.get('steps', [])]}", "applies_to": "tool_creation"}]
