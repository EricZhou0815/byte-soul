from goal_generator.goal_generator_interface import GoalGeneratorInterface

class GoalGenerator(GoalGeneratorInterface):
    def __init__(self, llm):
        self.llm = llm

    def generate_goals(self, soul, lessons, recent_goals):
        # MVP: static new goal
        return [{"goal_id": "G2", "description": "Multiply numbers by 3"}]
