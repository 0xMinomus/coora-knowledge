# Contributing to Coora Knowledge Vault

Thank you for reading `coora-knowledge`. By participating here, you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## STACK 2026 Competition Window Policy

This vault documents **Coora Student Space** by Team `0xAlpha` for **STACK 2026** (Case 1: Smarter Campus and Learning), organized by **GDGoC ITB**. Under competition originality rules, commits during the competition period (November to December 2026) are restricted to Team `0xAlpha` members.

External feedback and bug reports in Issues are welcome anytime. External pull requests are deferred until after the Final Phase concludes.

## Workflow for team contributors

- Follow [AGENTS.md](AGENTS.md) and [Coora - Protokol Memori Bersama.md](Coora%20-%20Protokol%20Memori%20Bersama.md). Never modify `AGENTS.md` or read-only `references/` files (`references/SHA256SUMS`).
- Create unique append-only session logs via `python3 tools/new_memory.py --area <frontend|backend|qa|pm> ...` from an isolated `memory/<area>/<id>` branch/worktree.
- Never publish raw survey exports, secrets, OAuth credentials, or respondent PII.
- Validate all WikiLinks and checksums before pushing:

```sh
python3 tools/check_vault.py
python3 -m unittest discover -s tools
```
