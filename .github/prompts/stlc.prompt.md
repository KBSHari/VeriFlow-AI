---
name: stlc
description: Start, resume, or check STLC execution.
agent: agent
argument-hint: "[status] [Jira Ticket ID]"
---

Use the STLC instructions in
.github/skills/stlc/SKILL.md.

Interpret the user's command arguments.

- No arguments: Start STLC; request Jira Ticket ID.
- Ticket ID: Start or resume that ticket.
- status: Show latest execution summary.
- status Ticket ID: Show that ticket's execution summary.

Follow pipeline.md for execution and recovery.
Never modify execution state in status mode.