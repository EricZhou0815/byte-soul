import json
import os

class MemoryManager:
    def __init__(self, base_path="./memory"):
        self.base_path = base_path
        os.makedirs(base_path, exist_ok=True)
        os.makedirs(f"{base_path}/episodic", exist_ok=True)
        os.makedirs(f"{base_path}/lessons", exist_ok=True)
        os.makedirs(f"{base_path}/tools", exist_ok=True)

    def _load_json(self, path):
        if not os.path.exists(path):
            return {}
        with open(path, "r") as f:
            return json.load(f)

    def _save_json(self, path, data):
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    # Soul
    def load_soul(self):
        return self._load_json(f"{self.base_path}/soul.json")

    # Goals
    def load_goals(self):
        return self._load_json(f"{self.base_path}/goals.json")

    def save_goals(self, goals):
        self._save_json(f"{self.base_path}/goals.json", goals)

    # Tools
    def load_tools(self):
        return self._load_json(f"{self.base_path}/tools/tools.json").get("tools", [])

    def save_tools(self, tools):
        self._save_json(f"{self.base_path}/tools/tools.json", {"tools": tools})

    # Lessons
    def load_lessons(self):
        return self._load_json(f"{self.base_path}/lessons/lessons.json").get("lessons", [])

    def save_lessons(self, lessons):
        self._save_json(f"{self.base_path}/lessons/lessons.json", {"lessons": lessons})

    # Episodic logs
    def save_episodic_log(self, goal_id, steps, results):
        path = f"{self.base_path}/episodic/{goal_id}.json"
        self._save_json(path, {"goal_id": goal_id, "steps": steps, "results": results})
