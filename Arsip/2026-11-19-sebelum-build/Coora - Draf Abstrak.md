# Coora — Draf Abstrak (Salinan Lokal)

Induk: [[PRD]] · Terkait: [[Coora - Memori Proyek]] · [[Coora - Survei Mahasiswa]] · [[Coora - Penilaian Proyek]] · [[Coora - Laporan Revisi Abstrak]]

> Disinkronkan 10 November 2026: **40 respons, 492 kata**. Susunan teks pengguna dipertahankan; footer hitungan dihapus, risiko integrasi ditambahkan. Ketua tim I Komang Andika Putra sudah ditandai sebagai team leader sesuai konfirmasi pengguna.

## Identitas di Dokumen

| Field | Isi |
| --- | --- |
| **Team name** | 0xAlpha |
| **Project title** | Coora Student Space |
| **Selected case** | Case 1: Smarter Campus and Learning |
| **Members** | I Komang Andika Putra (team leader) · A.A. Anggra Krishna Dananjaya · Kadek Sabda Abilian · Art Darrell Ridel Rumagit |

---

## Teks Abstrak Saat Ini

**Abstract**

**1. Problem.** Student groups may use separate applications for discussions, shared files, and task tracking, making responsibilities and progress harder to follow. In a preliminary study using a simulated asynchronous writing task, four of nine engineering students reported coordination difficulties [1]. Coora addresses coordination through a shared workspace for student projects.

**2. Intended Users.** Coora is intended for university students completing group assignments or projects. Coordinators would organize work, while members would access discussions, documents, schedules, assigned tasks, and progress in one workspace.

**3. Supporting Observations or Evidence.** In an exploratory survey of 40 higher-education students, 24 reported difficulty finding shared meeting times and 23 struggled to monitor inactive members or unfinished contributions. Thirty recorded task assignments in group chats, 35 used Google Docs, Sheets, or Slides, and twelve reported unrecorded voice-meeting decisions. Twenty-six selected chat and voice alongside a task board as important workspace features [2]. These observations support investigating integrated coordination; the sample does not establish prevalence or demonstrate product effectiveness.

**4. Proposed Solution and Core User Flow.** Coora is a planned web workspace centered on chat rooms, built-in voice rooms, Google Workspace integration, shared schedules, deadline reminders, and Kanban task management. A student would create a workspace, invite members, connect authorized Google files, and assign tasks with owners, deadlines, and status updates. Members would discuss work, consult the shared calendar, track progress, and edit Docs, Sheets, and Slides within Coora. AI would be an optional aid: with participants' consent, members could request discussion summaries and task suggestions, then review and edit them before adding approved tasks to the board. The core workspace would remain usable without AI.

**5. How It Differs from Existing Alternatives.** Discord supports chat and voice [3]; Notion supports documents, tasks [4], and AI meeting notes with follow-up actions [5]; Google Workspace supports comments and action items [6]. Coora brings communication, students' existing Google files, task tracking, and schedules into one workspace for student group projects. AI remains optional.

**6. Planned Technologies.** The planned stack is Flutter, Dart, with Golang and Supabase PostgreSQL. Gemini would support optional audio summaries, with the team's API key secured in the backend and daily usage limits [7, 8]. Google OAuth would authorize access to selected files [9]; Docs, Sheets, and Slides APIs would support programmatic document operations [10–12]. The team has tested real-time editing inside Coora without opening another tab.

**7. Expected Benefit and Development Plan.** Coora aims to make responsibilities and progress easier to follow. Voice communication has also been tested. Audio would be processed temporarily and deleted after processing. For the Semifinal (30 November), the team plans to complete and test the core workspace, invitations, chat, calendar, and Kanban. If selected for the Final Day (16 December), it would integrate optional audio summaries and connect reviewed task suggestions to Kanban during the build session. Evaluation would compare time and errors when students locate task owners, deadlines, and meeting follow-ups using Coora versus their existing workflow. Risk: integration reliability.

## Source Acknowledgments

*(Di luar hitungan kata abstrak sesuai handbook.)*

[1] Usher, M., Roll, I., Fuhrman, O., & Amir, O. (2025). [Supporting Coordination and Peer Editing in Students’ Online Collaborative Writing Processes](https://link.springer.com/article/10.1007/s40593-024-00450-w). International Journal of Artificial Intelligence in Education, 35, 1504-1527.

[2] 0xAlpha. (2026). [Student group-work and collaboration survey](https://docs.google.com/spreadsheets/d/116CQpVaWIxlZ8a8_f8EYem-Nl437PP4PCIQR-O4KDOg/edit?gid=1035106661#gid=1035106661). Responses collected 7–10 November 2026; snapshot of 40 higher-education responses. Unpublished team survey (Google Sheets).

[3] Discord. [Text Channels & Text Chat In Voice Channels](https://support.discord.com/hc/en-us/articles/4412085582359-Text-Channels-Text-Chat-In-Voice-Channels).

[4] Notion. [Show your team how to organize, track and manage work in Notion](https://www.notion.com/help/guides/teams-organize-track-manage-work-in-notion).

[5] Notion. [Take AI meeting notes in Notion](https://www.notion.com/help/ai-meeting-notes).

[6] Google Docs Editors Help. [Use comments, action items, & emoji reactions](https://support.google.com/docs/answer/65129?hl=en).

[7] Google AI for Developers. [Using Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key).

[8] Google AI for Developers. [Gemini API: Audio understanding](https://ai.google.dev/gemini-api/docs/audio).

[9] Google for Developers. [Choose Google Drive API scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth).

[10] Google for Developers. [Google Docs API: Requests and responses](https://developers.google.com/workspace/docs/api/concepts/request-response).

[11] Google for Developers. [Google Sheets API: Read and write cell values](https://developers.google.com/workspace/sheets/api/guides/values).

[12] Google for Developers. [Google Slides API: presentations.batchUpdate](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/batchUpdate).

## Hitungan Kata dan Verifikasi

| Bagian | Kata |
| --- | ---: |
| 1 | 51 |
| 2 | 32 |
| 3 | 80 |
| 4 | 107 |
| 5 | 55 |
| 6 | 67 |
| 7 | 100 |
| **Total Bagian 1–7** | **492** |

- Hitungan mencakup nomor/judul/sitasi; identitas, judul Abstract dan sumber dikecualikan. Jika kata bertanda hubung/dash dipisah: 500. Dialog word count native belum dibaca.
- Baris Current word count sudah dihapus untuk mengikuti template submission.
- Basis 40 respons terverifikasi (39 D3/D4/S1 + 1 D1), periode 7–10 November 2026. Angka 24/23/30/35/12; pilihan gabungan chat/voice dengan board 26.
- Pemindahan teks audio ke Bagian 7 dipertahankan. Stack Flutter/Dart dengan Golang/Supabase sesuai live, tidak dikembalikan ke React.
- Identitas empat anggota, tujuh bagian, dan 12 hyperlink sumber tetap ada. Risiko integrasi ditambahkan singkat sesuai guide template.
- **Ketua tim:** I Komang Andika Putra, dikonfirmasi pengguna 10 November 2026; penanda (team leader) sudah ditambahkan di blok identitas live.
- PDF QA terbaru dua halaman A4. Rincian [[Coora - Pemeriksaan Rules Final]].
