# Test Case Automation Pipeline

## Objective
Execute five skills with minimal tokens, tool calls,
and execution time while preserving quality and recovery.

## Skills
1. requirement-analysis
2. existing-test-case-analyzer
3. test-case-creation
4. test-case-reviewer
5. test-case-uploader

## Input
- Jira Story ID

## Execution

1. Load existing run state or initialize a new run.
2. Resume from the first incomplete or invalid stage.
3. Execute skills sequentially using validated JSON outputs.
4. Validate each output against its corresponding schema.
5. Save validated output and checkpoint after each stage.
6. Reuse previous results; never repeat completed work.

## State Management

- Create output/{ticket_id}/{run_id}/state.json at execution start.
- Save current stage, completed stages, approvals,
  upload progress, and Jira comment ID.
- Update state after every successful stage and upload.
- Write state atomically to prevent corruption.
- On restart, load the latest run for the ticket.
- Resume from the first incomplete or invalid stage.
- Never repeat completed stages with valid artifacts.
- Never repeat confirmed Zephyr uploads or Jira comments.
- Use deterministic code for state management.

## Approval Gates

### Gate 1: Before Test Case Creation
- Present missing and partial coverage.
- Require human approval for creation scope.
- Save approver, approved scope, and approval status.

### Gate 2: Before Zephyr Upload
- Present all reviewed test cases together.
- Obtain one human approval for the complete upload batch.
- Save approver, approval status, and approved content hash.
- Pass the confirmed batch approval to test-case-uploader.
- Do not request individual test-case approvals.
- Never upload changed or unapproved test cases.
## Routing

- ready/completed/passed: Continue.
- needs_clarification: Wait for human input.
- changes_required: Correct affected cases and re-review.
- error: Stop and save failure state.
- No missing coverage: Skip creation and upload.

## Execution Safeguards

- Check required Jira and Zephyr tools before execution.
- Validate outputs using JSON schemas, not LLM reasoning.
- Reuse completed stages and saved artifacts.
- Never repeat successful tool calls unnecessarily.
- Limit automatic review corrections to 2 cycles.
- Retry transient read failures once.
- Never blindly retry write operations.
- Stop on permission errors or critical failures.
- Track execution time and tool calls per stage.

## Recovery

- Save validated output after every completed stage.
- Save human approvals and approved content hashes.
- Resume from the first incomplete or invalid stage.
- Preserve previously completed valid work.
- Track each Zephyr upload independently.
- Reconcile uncertain writes before retrying.
- Never duplicate uploaded cases or Jira comments.

## Context Optimization

- Load only the current skill and its JSON contract.
- Pass only required inputs.
- Reuse Jira metadata, Zephyr results, and validated artifacts.
- Avoid redundant tool calls and unnecessary LLM reasoning.
- Use deterministic JSON validation and routing.

## Command Handling

- /stlc: Start execution; request Ticket ID if missing.
- /stlc TICKET-ID: Start or resume ticket execution.
- /stlc status: Summarize latest execution.
- /stlc status TICKET-ID: Summarize specified execution.

## Status Rules

- Read execution state without invoking other skills.
- Show current stage, completed stages, approvals,
  test case counts, errors, and upload results.
- Never modify state during status requests.

## Final Report

1. Generate `output/{ticket_id}/{run_id}/report.md` with complete execution details.
2. Post exactly one structured Jira comment on the original story.
3. Format the Jira comment professionally using headings, tables, and bullet points.
4. Include execution status, approved/reviewed/uploaded counts, uploaded test case keys and titles,   Zephyr folder, review status, and excluded scenarios.
5. Report only verified results. Clearly distinguish successful, failed, and excluded items.
6. Keep the Jira comment concise and stakeholder-friendly. Do not post a single-paragraph status message.
7. Save the confirmed Jira comment ID in `state.json`.
8. Verify existing comments before retrying to prevent duplicates.

## Token Usage Tracking

- Track actual input and output tokens for each of the five skills.
- Record total tokens and model-call count per skill.
- Capture usage from Copilot OpenTelemetry or available model-runtime metadata.
- Aggregate token usage across all five skills for the complete execution.
- Do not estimate or fabricate token counts.
- Record unavailable metrics as `null`.
- Include per-skill and total token usage in `report.md` when available.

## Rules

- Orchestrator owns execution, approvals, and recovery.
- Skills never invoke other skills.
- Stop on critical errors.
- Never upload without explicit human approval.
- Report only confirmed results.