from abc import ABC, abstractmethod

class PlannerInterface(ABC):
    @abstractmethod
    def plan_goal(self, goal_description: str, tools: list, lessons: list) -> list:
        """
        Plan the goal and generate a list of steps.
        Each step: {"step": int, "tool": "tool_name", "input": {...}}
        """
        pass
