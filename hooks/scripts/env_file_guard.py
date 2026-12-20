import json
import re
import sys

data = json.load(sys.stdin)

copilot = "toolName" in data
tool_args = data.get("toolArgs") or data.get("tool_input") or {}

content = json.dumps(tool_args)

pattern = r'(^|[/\\\s"\'=])\.env([.\w-]*)($|[/\\\s"\'])'

blocked = bool(re.search(pattern, content, re.IGNORECASE))

if blocked:
    message = "Blocked: Environment file access is restricted."

    if copilot:
        print(json.dumps({
            "permissionDecision": "deny",
            "permissionDecisionReason": message
        }))
        sys.exit(0)

    print(message, file=sys.stderr)
    sys.exit(2)

sys.exit(0)