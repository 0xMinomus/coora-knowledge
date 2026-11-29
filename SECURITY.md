# Security Policy

## Scope

This repository (`coora-knowledge`) stores product documentation, architecture records, competition reference PDFs, and team memory logs for Coora Student Space.

- Never commit `.env` files, API keys, OAuth tokens, SSH keys, or personal server IP credentials.
- Never commit raw public-test or survey spreadsheets containing respondent names, emails, or phone numbers. Publicly shared logs in Google Sheets are redacted, and vault notes store aggregate findings only.
- Reference PDFs in `references/` are read-only snapshots verified against `references/SHA256SUMS`.

## Reporting a concern

If you spot an accidental exposure of private data, broken link, or security concern, report it privately via [GitHub Private Vulnerability Reporting](https://github.com/0xMinomus/coora-knowledge/security/advisories/new) instead of posting publicly.
