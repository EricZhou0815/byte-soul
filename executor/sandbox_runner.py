import json
import math
import signal
import traceback
from RestrictedPython import compile_restricted, safe_globals

class SandboxRunner:
    def __init__(self, timeout_sec=2):
        self.timeout = timeout_sec

    def run_tool(self, code_str: str, inputs: dict):
        env = safe_globals.copy()
        env["inputs"] = inputs
        env["result"] = None
        env.update({
            "json_loads": json.loads,
            "json_dumps": json.dumps,
            "math_sqrt": math.sqrt
        })

        try:
            compiled = compile_restricted(code_str, "<string>", "exec")
        except Exception as e:
            return {"success": False, "error": f"Compilation Error: {str(e)}"}

        # Timeout setup
        signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TimeoutError("Timeout")))
        signal.alarm(self.timeout)
        try:
            exec(compiled, env)
            signal.alarm(0)
            output = env.get("result")
            if output is None:
                return {"success": False, "error": "Tool did not set 'result'"}
            return {"success": True, "output": output}
        except Exception:
            tb = traceback.format_exc()
            return {"success": False, "error": tb}
        finally:
            del env
