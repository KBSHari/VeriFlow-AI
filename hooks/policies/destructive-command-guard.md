# Destructive Command Guard

## Objective
Prevent accidental destructive operations.

## Rules
- Block recursive or forced deletion of important files and folders.
- Block disk formatting and partition operations.
- Block destructive Git commands such as force push and hard reset.
- Block commands that delete project files without authorization.
- Allow normal build, test, read, and write operations.
- Require human approval for potentially destructive operations.
- Never bypass this guard through command variations or shell chaining.