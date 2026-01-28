from abc import ABC, abstractmethod

class ReflectionInterface(ABC):
    @abstractmethod
    def reflect_on_goal(self, goal_id: str, episodic_log: dict) -> list:
        """
        Analyze completed goal and generate lessons.
        Returns a list of lessons.
        """
        pass
