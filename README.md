# VeriFlow AI

**AI-Powered Agentic Software Testing Lifecycle (STLC)**

VeriFlow AI is an agent-based QA automation project designed to streamline software testing activities using AI agents, structured workflows, and Jira and Zephyr Scale Cloud integrations.

## Overview

The project aims to improve QA productivity by coordinating specialized AI agents across the software testing lifecycle, from requirement analysis to test case publication.

## Agent Architecture

The pipeline consists of five specialized agents:

| Agent | Responsibility |
|---|---|
| Requirement Analyzer | Analyzes Jira requirements and identifies gaps or ambiguities. |
| Existing Test Case Analyzer | Evaluates existing Zephyr test coverage and identifies reuse, update, or creation needs. |
| Test Case Creator | Generates test cases based on approved requirements and test design practices. |
| Test Case Reviewer | Reviews test cases for quality, coverage, traceability, and duplication. |
| Test Case Uploader | Publishes approved test cases to Zephyr Scale Cloud. |

## Workflow

1. Analyze Jira requirements.
2. Identify requirement gaps and request clarification when necessary.
3. Analyze existing Zephyr test cases.
4. Prepare a requirement-to-test-case traceability matrix.
5. Obtain human approval.
6. Create or update test cases.
7. Review generated test cases.
8. Obtain publishing approval.
9. Publish approved test cases to Zephyr Scale Cloud.
10. Generate execution and pipeline reports.

## Technology and Integrations

- AI Agent Workflows
- Claude Code
- GitHub Copilot
- Jira
- Zephyr Scale Cloud
- MCP (Model Context Protocol)
- Python
- Markdown and JSON

## Project Structure

```text
VeriFlow-AI/
├── .claude/
├── .github/
│   ├── contracts/
│   ├── hooks/
│   ├── prompts/
│   └── skills/
├── contracts/
├── hooks/
│   ├── policies/
│   ├── scripts/
│   └── skills/
├── skills/
├── mcp.json
├── .gitignore
└── README.md
```

## Security

- Human approval before publishing test cases.
- Environment variables for sensitive credentials.
- `.env` excluded from version control.
- Destructive command protection.
- Environment file access protection.
- Validation before publishing test cases.

## Design Principles

- Specialized agents with clearly defined responsibilities.
- Requirement traceability throughout the testing lifecycle.
- Reuse existing test cases wherever appropriate.
- Human-in-the-loop approval for critical operations.
- Structured and auditable execution artifacts.
- Compatibility with Claude Code and GitHub Copilot workflows.

## Project Status

Active development.

## Disclaimer

This repository is intended for development and evaluation of AI-assisted QA automation workflows. Integration capabilities and production readiness should be validated in the target environment before deployment.