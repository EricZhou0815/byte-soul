README.md
# ByteSoul: Autonomous MVP Agent v3

This project is a **Minimal Viable Product (MVP)** of an autonomous agent capable of:

- Running 24/7  
- Executing goals with tools (sandboxed or system)  
- Generating new goals autonomously  
- Reflecting on completed goals to produce lessons  
- Creating new tools based on lessons  
- Persisting memory using JSON files  
- Flexible integration with LLMs (OpenAI, Ollama, or DummyLLM for testing)  

---

## **Project Structure**



agent/
├─ main.py # Entry point for the agent
├─ memory/
│ ├─ memory_manager.py # Handles JSON memory (goals, tools, lessons, soul)
│ ├─ soul.json
│ ├─ goals.json
│ ├─ tools/
│ │ └─ tools.json
│ └─ lessons/
│ └─ lessons.json
│ └─ episodic/ # Stores episodic logs per goal
├─ executor/
│ ├─ executor.py # Executes tools (system & sandboxed)
│ └─ sandbox_runner.py # Runs sandboxed user-created tools safely
├─ llm/
│ ├─ llm_interface.py # LLM interface for dependency injection
│ └─ dummy_llm.py # Dummy LLM for MVP testing
├─ goal_generator/
│ ├─ goal_generator_interface.py
│ └─ goal_generator.py
├─ planner/
│ ├─ planner_interface.py
│ └─ planner.py
├─ reflection/
│ ├─ reflection_interface.py
│ └─ reflection.py
└─ tool_creation/
├─ tool_creator_interface.py
└─ tool_creator.py
├─ requirements.txt
└─ README.md


---

## **Features**

- **Memory**: Persisted in JSON for goals, tools, lessons, soul, and episodic logs.  
- **Executor**: Runs tools; sandboxed for safety using `RestrictedPython`.  
- **Planner**: Creates goal execution steps (MVP: picks first tool).  
- **Reflection**: Generates lessons from completed goals.  
- **Tool Creator**: Creates new sandboxed tools from lessons.  
- **Goal Generator**: Generates new goals based on soul, lessons, and previous goals.  
- **LLM Integration**: Fully injectable; supports DummyLLM, OpenAI, Ollama, etc.  

---

## **Setup**

### 1. Clone project

```bash
git clone <your-repo-url>
cd agent
```

2. Create virtual environment
```
python -m venv agent_env
```

3. Activate virtual environment

Windows:
```
agent_env\Scripts\activate
```

Mac/Linux:
```
source agent_env/bin/activate
```

4. Upgrade pip
```
pip install --upgrade pip
```

5. Install dependencies
```
pip install -r requirements.txt
```

## **Usage**

```
python main.py
```

The agent will:

1. Load active goals from memory/goals.json

2. Plan steps using available tools

3. Execute tools (sandboxed for user-created tools)

4. Save episodic logs

5. Reflect on goal completion to generate lessons

6. Create new tools based on lessons

7. Generate new goals automatically

8. Persist all memory in JSON files

## **Memory Files**

- memory/soul.json → Agent - principles / life aspiration

- memory/goals.json → Active, completed, failed goals

- memory/tools/tools.json → System & sandboxed tools

- memory/lessons/lessons.json → Learned lessons

- memory/episodic/ → Step-by-step logs per goal

## **Extensibility**

- Swap LLM: Replace DummyLLM with OpenAI_LLM or Ollama_LLM by implementing LLMInterface.

- Add Tools: Add tools in tools.json or auto-create via ToolCreator.

- Planner/Reflection: Replace dummy logic with real LLM-based planning and reflection.

- Sandbox: All self-created tools run safely inside RestrictedPython sandbox.

## **Requirements**

```
python>=3.10
RestrictedPython>=6.1
openai>=1.31.0
requests>=2.31.0
numpy>=1.26.0
```

## **Future Improvements**

- Smart multi-step planning using lessons and LLM

- Advanced reflection and tool creation with real code generation

- Adaptive goal prioritization based on success/failure

- Integration with local or cloud LLMs for autonomous reasoning