from tool_creation.tool_creator_interface import ToolCreatorInterface

class ToolCreator(ToolCreatorInterface):
    def __init__(self, llm):
        self.llm = llm  # Injected LLMInterface

    def create_tools_from_lessons(self, lessons: list) -> list:
        """
        MVP: create dummy tools from lessons
        Future: use LLM to create actual code or tool spec
        """
        new_tools = []
        for idx, lesson in enumerate(lessons):
            tool_name = f"tool_from_lesson_{idx+1}"
            new_tools.append({
                "tool_name": tool_name,
                "description": f"Auto-generated tool based on lesson: {lesson['lesson']}",
                "sandboxed": True,
                "code": "def run(inputs):\n    result = 'MVP tool executed'\n    return result\nresult = run(inputs)"
            })
        return new_tools
