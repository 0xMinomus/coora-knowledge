# Coora — Abstrak Final sebagai Acuan

    Sumber: references/0xAlpha_Abstract.pdf, diberikan Andika 19 November 2026.
    Judul berkas catatan dipertahankan untuk WikiLink lama; isi kini transkripsi PDF final.
    PDF tidak disunting. Google Docs historis tidak dibaca ulang atau diubah pada sesi ini.
    Hitungan Bagian 1–7: 494 token whitespace termasuk judul/sitasi (regex alternatif 495).
    Angka lama 491/492 tidak lagi dipakai sebagai hitungan versi final ini.
    Identitas: tim 0xAlpha; Coora Student Space; Case 1: Smarter Campus and Learning;
    I Komang Andika Putra (Leader), A.A. Anggra Krishna Dananjaya,
    Kadek Sabda Abilian, Art Darrell Ridel Rumagit.

    ## Transkripsi Bagian 1–7

    1. Problem. Student groups may use separate applications for discussions, shared files, and task tracking, making responsibilities and progress harder to follow. In a preliminary study using a simulated asynchronous writing task, four of nine engineering students reported coordination difficulties [1].

2. Intended Users. Coora is intended for university students completing group assignments or projects. Coordinators would organize work, while members would access discussions, documents, schedules, assigned tasks, and progress in one workspace.

3. Supporting Observations or Evidence. In an exploratory survey of 40 higher-education students, 24 reported difficulty finding shared meeting times and 23 struggled to monitor inactive members or unfinished contributions. Thirty recorded task assignments in group chats, 35 used Google Docs, Sheets, or Slides, and twelve reported unrecorded voice-meeting decisions. Twenty-six selected chat and voice alongside a task board as important workspace features [2]. These observations support investigating integrated coordination; the sample does not establish prevalence or demonstrate product effectiveness.

4. Proposed Solution and Core User Flow. The first version of Coora would be a web workspace with chat rooms, built-in voice rooms, Google Workspace integration, shared schedules, deadline reminders, and a Kanban board. A student would create a workspace, invite members, connect authorized Google files, and assign tasks with owners, deadlines, and status updates. Members would discuss work, consult the shared calendar, track progress, and edit Docs, Sheets, and Slides within Coora. Later, with participants' consent, members could request AI-generated discussion summaries and task suggestions, then review and edit them before adding approved tasks to the board. The core workspace would remain usable without AI.

5. How It Differs from Existing Alternatives. Discord supports chat and voice [3]; Notion supports documents, tasks [4], and AI meeting notes with follow-up actions [5]; Google Workspace supports comments and action items [6]. In one Coora workspace, students would meet by voice, edit their existing Google files, and track agreed follow-up tasks on a Kanban board.

6. Planned Technologies. The planned stack is Flutter, Dart, with Golang and Supabase PostgreSQL. Gemini would support optional audio summaries, with the team's API key secured in the backend and daily usage limits [7, 8]. Google OAuth would authorize access to selected files [9]; Docs, Sheets, and Slides APIs would support programmatic document operations [10–12]. The team has tested real-time editing inside Coora without opening another tab.

7. Expected Benefit and Development Plan. Coora aims to make responsibilities and progress easier to follow. Voice communication has also been tested. Coora would delete its temporary audio buffer after processing. For the Semifinal (30 November), the team plans to complete and test the core workspace, invitations, chat, calendar, and Kanban. If selected for the Final Day (16 December), it would integrate optional audio summaries and connect reviewed task suggestions to Kanban during the build session. The team would compare Coora with students' current workflow, measuring how long groups take to agree on a meeting time and how quickly and accurately they find task owners, deadlines, and follow-ups. Risk: integration reliability.

## Source Acknowledgments — transkripsi

Source Acknowledgments.
[1] Usher, M., Roll, I., Fuhrman, O., & Amir, O. (2025). Supporting Coordination and Peer Editing in Students’
Online Collaborative Writing Processes. International Journal of Artificial Intelligence in Education, 35,
1504-1527.
[2] 0xAlpha. (2026). Student group-work and collaboration survey. Responses collected 7–10 November
2026; snapshot of 40 higher-education responses. Unpublished team survey (Google Sheets).
[3] Discord. Text Channels & Text Chat In Voice Channels.
[4] Notion. Show your team how to organize, track and manage work in Notion.
[5] Notion. Take AI meeting notes in Notion.
[6] Google Docs Editors Help. Use comments, action items, & emoji reactions.
[7] Google AI for Developers. Using Gemini API keys.
[8] Google AI for Developers. Gemini API: Audio understanding.
[9] Google for Developers. Choose Google Drive API scopes.
[10] Google for Developers. Google Docs API: Requests and responses.
[11] Google for Developers. Google Sheets API: Read and write cell values.
[12] Google for Developers. Google Slides API: presentations.batchUpdate.

    ## Perubahan penting dari draf lokal lama

    Evaluasi kini mencakup waktu kelompok menyepakati jadwal rapat selain kecepatan/akurasi
    menemukan pemilik, deadline dan follow-up. Privasi berbunyi penghapusan buffer audio
    sementara Coora setelah pemrosesan, tanpa jaminan retensi penyedia eksternal.
    Rincian checksum dan tautan sumber: [[Coora - Sumber Acuan]].
