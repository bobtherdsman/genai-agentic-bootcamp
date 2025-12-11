import json
from typing import Any, Dict, List

# TODO: Plug in your LLM client here (Bedrock, local, etc.)
def call_llm(system_prompt: str, messages: List[Dict[str, str]]) -> str:
    """Return a fake JSON tool call or a simple echo.

    Replace this with a real LLM call that follows the contract in the system prompt.
    """
    last = messages[-1]["content"]
    if "calc" in last.lower():
        return json.dumps({"tool": "calculator", "args": {"expression": "40+2"}})
    return "I'm a dummy agent. You asked: " + last

def tool_calculator(expression: str) -> str:
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"

TOOLS = {
    "calculator": tool_calculator,
}

def agent_loop():
    system = (
        "You are an agent that can use tools. "
        "To use a tool, reply ONLY with JSON: {"tool": "name", "args": {...}}. "
        "Otherwise reply with normal text."
    )
    history: List[Dict[str, str]] = []

    while True:
        user_input = input("\nUser: ")
        if user_input.lower() in {"exit", "quit"}:
            break

        history.append({"role": "user", "content": user_input})
        reply = call_llm(system, history)

        # Try to parse a tool call
        try:
            data = json.loads(reply)
            if isinstance(data, dict) and "tool" in data:
                tool_name = data["tool"]
                args = data.get("args", {})
                tool_fn = TOOLS.get(tool_name)
                if tool_fn:
                    result = tool_fn(**args)
                    print(f"[Tool:{tool_name}] → {result}")
                    # In a real loop you'd feed this back to the LLM
                    continue
        except Exception:
            pass

        print("Agent:", reply)

if __name__ == "__main__":
    agent_loop()