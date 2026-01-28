from abc import ABC, abstractmethod

class ToolCreatorInterface(ABC):
    @abstractmethod
    def create_tools_from_lessons(self, lessons: list) -> list:
        """
        Generate new tool definitions from lessons.
        Returns list of tool dicts suitable for tools.json.
        """
        pass
