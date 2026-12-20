---
name: test-case-uploader
description: >
  Upload reviewed and human-approved test cases to Zephyr Scale.
  Reuse Jira story metadata, maintain folder hierarchy,
  and prevent duplicate uploads. Invoked by the orchestrator.
allowed-tools:
  - Read
  - Grep
  - Glob
  - mcp__atlassian__getJiraIssue
  - mcp__zephyr__getFolders
  - mcp__zephyr__createFolder
  - mcp__zephyr__getTestCases
  - mcp__zephyr__createTestCase
  - mcp__zephyr__createTestSteps
---

# Test Case Uploader

## Input
- Approved Test Case Creation JSON
- Passed Test Case Review JSON
- Single human approval for the complete upload batch (Gate 2)
- Jira story metadata or previous agent output\

## Instructions

1. Verify that:
   - Test-case review status is passed.
   - Gate 2 human approval is approved.
   - The approved content hash matches the test cases being uploaded.

   Treat Gate 2 approval as authorization to upload the entire approved batch.
   Do not request approval separately for individual test cases.
   Do not pause between test-case uploads for additional approval.

2. Resolve folder details:
   - Ticket ID: Reuse input or extract from Jira story.
   - Sprint Name: Reuse input or extract from Jira Sprint field.
   - Fetch Jira only if required metadata is missing.
   - Ask human if Sprint Name is unavailable or ambiguous.

3. Locate Zephyr folder hierarchy:
   Sprint Name → Ticket ID → Test Cases.
   Reuse existing folders; create only missing folders.

4. Validate required fields and test steps before upload.
   - Upload only non-empty steps with actions and expected results.
   - Never upload empty or default placeholder steps.
   - Stop and report if any required step is missing.

5. Check for existing cases; skip duplicates.
   Never overwrite existing test cases.

6. Upload approved cases with metadata, steps,
   expected results, and Jira traceability.

7. Return confirmed results following:
   contracts/test-case-uploader.schema.json

## Upload Safety

- Upload all test cases covered by the confirmed Gate 2 approval.
- Do not request additional per-test-case approval.
- Do not upload cases outside the approved scope or with changed content.
- Validate Zephyr field mappings before upload.
- Map priority and labels to supported Zephyr values.
- Confirm required write permissions are configured.
- Reuse existing Sprint and Story folders.
- Upload only validated steps; never include empty or default placeholder steps.
- Verify persisted steps and Jira links after creation.
- Save each confirmed Zephyr test ID immediately.
- Reconcile uncertain uploads before retrying.
- Stop on permission errors or unexpected data changes.

## Rules
- Never upload without explicit human approval.
- Never assume or invent Sprint Name or Ticket ID.
- Never create duplicate folders or test cases.
- Never upload incomplete test cases.
- Reuse data; avoid redundant tool calls.
- Handle partial failures without duplicate retries.
- Return results to the orchestrator.