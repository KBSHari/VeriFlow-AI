import json
import re
import sys

data = json.load(sys.stdin)
copilot = "toolName" in data

tool = data.get("toolName") or data.get("tool_name", "")
args = data.get("toolArgs") or data.get("tool_input") or {}

command = str(args).lower()

patterns = [
    r"\brm\s+-rf\b",
    r"\brmdir\s+/s\b",
    r"\bdel\s+/s\b",
    r"\bremove-item\b.*(-recurse|-force)",
    r"\bgit\s+reset\s+--hard\b",
    r"\bgit\s+clean\s+-[^\s]*f",
    r"\bgit\s+push\b.*--force",
    r"\bdiskpart\b"
]

terminal_tools = {
    "bash", "powershell", "run_in_terminal",
    "terminal", "shell"
}

blocked = (
    tool.lower() in terminal_tools
    and any(re.search(p, command) for p in patterns)
)

if blocked:
    message = "Blocked: Destructive command detected."
    if copilot:
        print(json.dumps({
            "permissionDecision": "deny",
            "permissionDecisionReason": message
        }))
        sys.exit(0)
    print(message, file=sys.stderr)
    sys.exit(2)

sys.exit(0)