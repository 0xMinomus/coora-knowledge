<p align="center">
  <img src="assets/coora-banner.png" alt="Coora Knowledge Vault" width="760" />
</p>

<h3 align="center">Shared Obsidian memory vault linking Team 0xAlpha's product specs, technical design, QA evidence, and cross-session notes.</h3>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache_2.0-green.svg" alt="License: Apache-2.0" /></a>
  <img src="https://img.shields.io/badge/vault-Obsidian_Markdown-7C3AED.svg" alt="Obsidian Vault" />
  <img src="https://img.shields.io/badge/team-0xAlpha-111827.svg" alt="Team 0xAlpha" />
  <a href="#stack-2026-and-team-0xalpha"><img src="https://img.shields.io/badge/GDGoC_ITB-STACK_2026_Semifinalist-2563EB.svg" alt="GDGoC ITB STACK 2026 Semifinalist" /></a>
</p>

<p align="center">
  <a href="https://www.coora.tech"><strong>Live App</strong></a>
  ·
  <a href="https://github.com/0xMinomus/coora-frontend">Frontend Repo</a>
  ·
  <a href="https://github.com/0xMinomus/coora-backend">Backend Repo</a>
  ·
  <a href="https://docs.google.com/spreadsheets/d/1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ/edit">QA Log (10/10)</a>
  ·
  <a href="https://docs.google.com/spreadsheets/d/1uayOfMc37_R8AMjUISCHCv_kG3CkYfFlu0mCPVlzy2A/edit#gid=512864113">Public Backlog</a>
  ·
  <a href="https://drive.google.com/drive/folders/1fWxvbUeUnuXVsB0xnOVbVnyhI3I7-6T6">UI Screenshots</a>
</p>

---

## Table of contents

- [About](#about)
- [STACK 2026 and Team 0xAlpha](#stack-2026-and-team-0xalpha)
- [Shared Obsidian Memory Graph](#shared-obsidian-memory-graph)
- [Repository layout](#repository-layout)
- [Workspace setup](#workspace-setup)
- [Governance and Data Hygiene](#governance-and-data-hygiene)
- [Code of Conduct](#code-of-conduct)
- [Security](#security)
- [License](#license)

## About

`coora-knowledge` is **Team 0xAlpha's shared Obsidian memory vault** for **Coora Student Space**. Instead of burying context in private chat threads or duplicating specs inside code repositories, it gives both human teammates and coding agents one linked Markdown workspace to record, trace, and read each other's decisions, architecture updates (`[[PRD]]`, `[[TRD]]`), QA evidence, and session handoffs (`Memori/`).

Working vault notes and internal discussions are kept in Indonesian for fast team collaboration, while competition deliverables (Proposal, Video, Backlog, and this README) are published in English per competition guidelines. Remember that `PRD.md` and `TRD.md` define internal specifications and designs, whereas code tests and live snapshots in `coora-frontend` and `coora-backend` serve as implementation proof.

## STACK 2026 and Team 0xAlpha

**Coora Student Space** is Team `0xAlpha`'s entry for **STACK 2026** (Case 1: Smarter Campus and Learning), organized by **Google Developer Groups on Campus, Institut Teknologi Bandung (GDGoC ITB)**. We thank the GDGoC ITB organizing committee and mentors for structuring a competition that values working software, honest data reporting, and transparent documentation.

| Member | GitHub | Role |
|---|---|---|
| I Komang Andika Putra | `@0xMinomus` | Leader / Product Manager |
| A.A. Anggra Krishna Dananjaya | `@NeffexRa` | UI/UX and Frontend |
| Art Darrell Ridel Rumagit | `@adrr-dev` | Backend and Database |
| Kadek Sabda Abilian | - | QA and UX |

### Scope boundary: Semifinal vs Final Day

- **Semifinal Core (Built and Live on `https://www.coora.tech`):** Google Sign-In (PKCE S256), multi-workspace Kanban board, real-time WebSocket chat with attachments and voice notes, Calendar with group Availability intersection (`FR-19`), Keep-Alive Google Workspace file embeds (`drive.file`), LiveKit voice rooms, YouTube Music Jam, Web Push, and all `17` `Semifinal Freeze (29-30 Nov)` backlog items fixed or improved.
- **Planned for Final Day (16 December 2026, Not Built Yet):**
  1. **AI audio-room summary and task delegation:** consent prompt, temporary LiveKit audio capture sent to server-side Gemini within a 60 min/user/day free cap, temporary buffer deletion after processing, and bilingual ID/EN extraction with edit/undo.
  2. **Voice room camera and screen sharing:** camera toggle (off by default on join) and screen/window/tab sharing inside LiveKit rooms with zero video recording.
  3. **Expanded workspace files and built-in tools:** Google Forms, Keep, and Colab connectors with external link fallback, plus workspace notepad and drawing canvas stored in PostgreSQL.

## Shared Obsidian Memory Graph

Every team member and AI assistant writes uniquely named session notes under `Memori/<area>/` linked back via WikiLinks to core documents (`[[PRD]]`, `[[TRD]]`, `[[Coora - Memori Proyek]]`, and `[[Coora - Roadmap Semifinal dan Final]]`). Opening this repository in Obsidian shows the complete knowledge graph across frontend, backend, QA, and PM work, while `python3 tools/check_vault.py` enforces zero broken links before every push:

<p align="center">
  <img src="assets/obsidian-graph.jpg" alt="Obsidian graph view connecting Coora specs and shared team memory notes" width="900" />
</p>

## Repository layout

<p align="center">
  <img src="assets/repo-guide/coora-repo-guide.png" alt="Coora three-repository workspace layout" width="760" />
</p>

### Three-repository architecture

| Repository | Purpose | Link |
|---|---|---|
| **coora-frontend** | Flutter Web + WASM client deployed on Vercel (`https://www.coora.tech`) | [0xMinomus/coora-frontend](https://github.com/0xMinomus/coora-frontend) |
| **coora-backend** | Go 1.27 + Supabase PostgreSQL API (`https://api.coora.tech`) | [0xMinomus/coora-backend](https://github.com/0xMinomus/coora-backend) |
| **coora-knowledge** (this vault) | Specs, competition references, QA records, and memory logs | [0xMinomus/coora-knowledge](https://github.com/0xMinomus/coora-knowledge) |

### Key vault entry points

- `[[Coora - Memori Proyek]]` · Current high-level project status and active milestones
- `[[PRD]]` · Product Requirements Document aligned with the final competition abstract
- `[[TRD]]` · Technical Requirements Document covering Go, Flutter WASM, PostgreSQL, and LiveKit
- `[[Coora - Roadmap Semifinal dan Final]]` · Build schedule from Semifinal Freeze through Final Day
- `[[Coora - Indeks Memori]]` · Chronological index of engineering, QA, and PM logs in `Memori/`
- `[[Coora - Protokol Memori Bersama]]` · Worktree, branching, and append-only memory rules
- `[[Coora - Sumber Acuan]]` · Authoritative competition source documents and checksums
- `[[Coora - Status Repository]]` · Repository inventory and protection checklist
- `[[AGENTS]]` · Shared operating instructions for team members and coding agents

## Workspace setup

Clone all three repositories side by side inside a single `coora-workspace/` folder. Opening `coora-knowledge/` as an Obsidian vault is optional.

```sh
mkdir coora-workspace
cd coora-workspace
gh repo clone 0xMinomus/coora-frontend
gh repo clone 0xMinomus/coora-backend
gh repo clone 0xMinomus/coora-knowledge
```

Before pushing changes to `coora-knowledge`, verify all WikiLinks, reference PDF checksums, and tooling unit tests:

```sh
cd coora-knowledge
python3 tools/check_vault.py
python3 -m unittest discover -s tools
```

## Governance and Data Hygiene

- **Isolated worktrees and append-only memory:** Team members create unique session records via `python3 tools/new_memory.py --area <frontend|backend|qa|pm> ...` from dedicated `memory/<area>/<id>` branches to prevent merge conflicts across concurrent sessions.
- **Protected files:** `AGENTS.md` across all three repositories must not be edited or deleted without explicit approval from `@0xMinomus`. Read-only competition PDFs in `references/` (`0xAlpha_Abstract.pdf` and `Handbook STACK 2026.pdf`) are checksum-locked via `references/SHA256SUMS`.
- **Archived history:** Pre-build bootstrap drafts remain read-only under `Arsip/2026-11-19-sebelum-build/` and are not active specifications.
- **No PII or secrets:** Raw survey CSVs, respondent emails/phone numbers, `.env` credentials, OAuth client secrets, and local Obsidian `.obsidian/` configs are excluded from the repository.

## Code of Conduct

This repository follows our [Code of Conduct](CODE_OF_CONDUCT.md).

## Security

See [SECURITY.md](SECURITY.md) for data-hygiene guarantees and private vulnerability reporting.

## License

Original documentation, markdown notes, and Python verification scripts authored by Team `0xAlpha` are licensed under the Apache License, Version 2.0 (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).

Competition reference documents included in `references/` (such as `references/Handbook STACK 2026.pdf`) remain the copyright of **GDGoC ITB** and are included solely as read-only reference snapshots, excluded from the Apache-2.0 grant.
