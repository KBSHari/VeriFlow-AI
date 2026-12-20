---
name: stlc
description: >
  Start, resume, or check STLC test automation execution.
  Uses the centralized pipeline and saved execution state.
---

# STLC Command

## Input
- Jira Ticket ID (optional)
- status (optional)

## Instructions

1. Read the user's command arguments.

2. If status:
   - Read the latest or specified ticket execution state.
   - Summarize completed, current, and pending stages.
   - Include approvals, test counts, failures, and upload status.
   - Do not execute skills or modify execution state.

3. Otherwise:
   - Ask for Jira Ticket ID if missing.
   - Read pipeline.md.
   - Load existing execution state or initialize a new run.
   - Start or resume execution from the last valid checkpoint.
   - Follow pipeline approval and validation rules.

4. Return concise execution results.

## Rules
- Never restart completed valid stages.
- Never bypass human approval.
- Never repeat successful tool calls unnecessarily.
- Use pipeline.md as the single orchestration source.