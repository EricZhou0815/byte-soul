from planner.planner_interface import PlannerInterface

class Planner(PlannerInterface):
    def __init__(self, llm):
        self.llm = llm  # Injected LLMInterface for future smart planning

    def plan_goal(self, goal_description: str, tools: list, lessons: list) -> list:
        """
        For MVP: dummy plan - just pick the first available tool.
        In future, LLM can create multi-step plans using lessons.
        """
        if not tools:
            return []

        # Pick first tool as a step
        return [{"step": 1, "tool": tools[0]["tool_name"], "input": {"numbers": [1, 2, 3]}}]
