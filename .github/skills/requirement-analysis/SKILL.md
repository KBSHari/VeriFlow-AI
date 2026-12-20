---
name: requirement-analysis
description: >
  Use when analyzing a Jira story for functional test automation.
  Read the complete story including comments, identify testable
  requirements, and clarify functional behavior before test
  scenario creation. Invoked by the orchestrator.
allowed-tools:
  - Read
  - Grep
  - Glob
  - mcp__atlassian__getJiraIssue
---

# Requirement Analysis

## Input
- Jira Story ID

## Instructions

1. Retrieve the complete Jira story:
   - Summary and description
   - Acceptance criteria
   - All comments, including paginated comments
   - Relevant linked requirements
   - Sprint Name and Jira Story ID

2. Analyze:
   - Functional behavior
   - Business rules
   - Input validation
   - Positive and negative behavior
   - Boundary conditions
   - Error handling

3. Include relevant clarifications from Jira comments.
   Identify missing, ambiguous, or conflicting requirements.
   Preserve source references.

4. Ask exactly 5 story-specific functional-testing
   questions before test scenario creation.

5. Never ask about environment, deployment,
   infrastructure, performance, or non-functional testing.

6. Wait for user answers.
   Proceed with unresolved questions only when
   explicitly requested.

7. Return structured output following:
   contracts/requirement-analysis.schema.json
   Include sprint_name when available.

## Optimization

- Ask exactly 5 functional clarification questions.
- Reuse the original Jira story and comments.
- On clarification, update only affected requirements.
- Do not repeat complete requirement analysis.
- Preserve accepted gaps and human decisions.

## Rules

- Use Jira as the source of truth, including relevant comments.
- Never invent missing requirements or expected results.
- Identify concise positive, negative, boundary, and error scenarios.
- Do not generate detailed test steps or automation code.
- Preserve requirement and comment traceability.
- Never modify Jira.
- Reuse retrieved data; avoid redundant tool calls.
- Return minimal structured output to the orchestrator.
- Never invoke downstream skills directly.