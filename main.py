import time
from memory.memory_manager import MemoryManager
from executor.executor import Executor
from goal_generator.goal_generator import GoalGenerator
from planner.planner import Planner
from reflection.reflection import Reflection
from tool_creation.tool_creator import ToolCreator
from llm.openai_llm import OpenAI_LLM

# -----------------------------
# Initialize components
# -----------------------------
memory = MemoryManager()
tools = memory.load_tools()

executor = Executor(tools)
llm = DummyLLM()  # Replace with OpenAI_LLM or Ollama_LLM if desired

goal_generator = GoalGenerator(llm)
planner = Planner(llm)
reflection = Reflection(llm)
tool_creator = ToolCreator(llm)

LOOP_INTERVAL = 5  # seconds

# -----------------------------
# Agent main loop
# -----------------------------
while True:
    soul = memory.load_soul()
    goals_data = memory.load_goals()
    active_goals = goals_data.get("active", [])

    if not active_goals:
        print("No active goals. Waiting for new goals...")
        time.sleep(LOOP_INTERVAL)
        continue

    for goal in active_goals:
        print(f"\n=== Executing Goal: {goal['goal_id']} - {goal['description']} ===")

        # -----------------------------
        # 1️⃣ Plan steps
        # -----------------------------
        current_tools = memory.load_tools()
        lessons = memory.load_lessons()
        steps = planner.plan_goal(goal["description"], current_tools, lessons)
        print("Planned Steps:", steps)

        # -----------------------------
        # 2️⃣ Execute steps
        # -----------------------------
        results = []
        for step in steps:
            tool_name = step["tool"]
            inputs = step.get("input", {})
            result = executor.execute_tool(tool_name, inputs)
            print(f"Step executed - Tool: {tool_name}, Result: {result}")
            results.append(result)

        # Save episodic log
        memory.save_episodic_log(goal["goal_id"], steps, results)

        # -----------------------------
        # 3️⃣ Reflection
        # -----------------------------
        lessons_generated = reflection.reflect_on_goal(goal["goal_id"], {"steps": steps, "results": results})
        print("Lessons Generated:", lessons_generated)
        memory.save_lessons(lessons + lessons_generated)

        # -----------------------------
        # 4️⃣ Tool Creation
        # -----------------------------
        new_tools = tool_creator.create_tools_from_lessons(lessons_generated)
        if new_tools:
            print("New Tools Created:", [t["tool_name"] for t in new_tools])
            memory.save_tools(current_tools + new_tools)
            # Update executor with new tools
            executor = Executor(memory.load_tools())

        # -----------------------------
        # 5️⃣ Generate new goals
        # -----------------------------
        new_goals = goal_generator.generate_goals(soul, lessons_generated, [goal])
        if new_goals:
            print("New Goals Generated:", [g["goal_id"] for g in new_goals])
            # Add new goals to active goals
            goals_data.setdefault("active", []).extend(new_goals)

        # Mark current goal as completed
        goals_data["active"] = [g for g in goals_data.get("active", []) if g["goal_id"] != goal["goal_id"]]
        goals_data.setdefault("completed", []).append(goal)

        # Save updated goals
        memory.save_goals(goals_data)

    # Wait before next iteration
    time.sleep(LOOP_INTERVAL)
