---
name: test-case-creation
description: >
  Generate ISTQB-aligned functional test cases from approved
  Jira requirements and identified coverage gaps.
  Prepare review-ready test cases without publishing.
  Invoked by the orchestrator.
allowed-tools:
  - Read
  - Grep
  - Glob
---

# Test Case Creation

## Input
- Requirement Analysis JSON
- Existing Test Case Analyzer JSON
- Human-approved creation scope
- Approver name

## Instructions

1. Generate test cases only for approved missing
   scenarios and partial coverage gaps.

2. Apply relevant ISTQB test design techniques:
   - Equivalence Partitioning
   - Boundary Value Analysis
   - Decision Table Testing
   - State Transition Testing
   - Use Case Testing

3. Each test case must include:
   - Title: Start with functionality name, never "Verify".
   - Preconditions: Include when required.
   - Test Data: Use relevant, requirement-supported data.
   - Steps: Clear, actionable, sequential actions.
   - Expected Results: Specific, verifiable results for each step.
   - Priority: High, Normal, or Low.
   - Owner: Human approver's name.
   - Reference: Jira scenario ID.
   - Labels:
     - AI-created: Mandatory.
     - Smoke: Only for critical smoke-test scenarios.
     - Regression: Only when regression coverage is applicable.
     - Both Smoke and Regression may apply.

4. Select only applicable ISTQB techniques.
   Avoid redundant tests and unnecessary combinations.

5. Assign priority based on business impact,
   functional criticality, and failure risk.

6. Return structured JSON following:
   contracts/test-case-creation.schema.json

## Rules

- Generate only approved functional coverage.
- Reuse existing tests; never duplicate covered scenarios.
- Keep test steps executable and expected results verifiable.
- Never invent business rules or expected behavior.
- Flag missing information instead of assuming.
- Never upload or modify Zephyr Scale test cases.
- Return results to the orchestrator for review.