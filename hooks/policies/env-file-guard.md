# Env File Guard

## Objective
Protect environment files and sensitive credentials.

## Rules
- Block unauthorized reading of `.env` files.
- Block modification or deletion of `.env` files.
- Protect `.env`, `.env.*`, and credential files.
- Never expose API tokens, passwords, or secrets in logs or outputs.
- Allow access only when explicitly required and authorized.
- Never copy secrets into reports, artifacts, or chat responses.