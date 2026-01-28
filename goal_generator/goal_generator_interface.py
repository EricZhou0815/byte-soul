from abc import ABC, abstractmethod

class GoalGeneratorInterface(ABC):
    @abstractmethod
    def generate_goals(self, soul, lessons, recent_goals):
        pass
