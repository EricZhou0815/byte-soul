from sandbox_runner import SandboxRunner

class Executor:
    def __init__(self, tools, timeout_sec=2):
        self.tools = {t["tool_name"]: t for t in tools}
        self.sandbox_runner = SandboxRunner(timeout_sec)

    def execute_tool(self, tool_name, inputs):
        tool = self.tools.get(tool_name)
        if not tool:
            return {"success": False, "error": f"Tool {tool_name} not found"}

        if tool.get("sandboxed", False):
            return self.sandbox_runner.run_tool(tool["code"], inputs)
        else:
            # System tool: simulate web search
            if tool_name == "web_search":
                query = inputs.get("query", "")
                return {"success": True, "output": [f"Search result for '{query}'"]}
            return {"success": False, "error": "Unknown system tool"}
