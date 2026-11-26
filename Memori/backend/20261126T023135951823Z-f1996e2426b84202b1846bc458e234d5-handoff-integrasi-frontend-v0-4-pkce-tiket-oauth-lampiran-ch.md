# Handoff integrasi frontend v0.4 PKCE tiket OAuth lampiran chat Google Forms Notes dan Web Push

- Waktu UTC: 2026-11-26T02:31:35.951823+00:00
- Area: backend
- Status: selesai; pushed ke `0xMinomus/coora-backend` `main` (`6bc262b`)
- Branch: memory/backend/handoff-frontend-v04-20261126
- Referensi kode: `0xMinomus/coora-backend@6bc262b` (`HANDOFF.md`, `ENDPOINT.md`, `api/openapi.yaml`, `PROGRESS.md`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261126T022010425965Z-335c00be661c4e249d3fad91b345194d-perbaikan-terpadu-backend-chat-attachment-google-forms-notes]]

## Konteks dan perubahan

Dokumen `HANDOFF.md` dan `PROGRESS.md` di `coora-backend` telah diselaraskan dengan kontrak API `v0.4` (`455f7d6` & `6bc262b`), melengkapi pembaruan `ENDPOINT.md` dan `api/openapi.yaml` sebelumnya agar agen/tim `coora-frontend` memiliki panduan integrasi lengkap dan daftar breaking changes:

1. **Breaking Changes Wajib Diadaptasi di `coora-frontend`**:
   - **Google Drive OAuth (`F-06`)**: `GET /api/v1/google/oauth/url` sekarang mengembalikan **`410 Gone`**. Ganti dengan panggil `POST /api/v1/google/oauth/ticket` (Bearer) → buka `start_url` (`/api/v1/google/oauth/start?ticket=<ticket>`, TTL `120` detik, berlaku sekali pakai) di tab baru (`_blank`).
   - **Google Login Browser (`F-01`)**: `GET /api/v1/auth/google/url` mengembalikan **`410 Gone`**. Gunakan `GET /api/v1/auth/google/start?redirect_to=...&code_challenge=...&code_challenge_method=S256` lalu kirim `{"code","code_verifier"}` ke `POST /api/v1/auth/google/exchange`.
   - **WebSocket & Media Ticket**: tersedia `POST /api/v1/auth/ws-ticket` (Bearer → `{"ticket","expires_in":30}`) untuk `wss://.../ws?ticket=<ws_ticket>`, `/attachments/:attachmentId?ticket=...`, dan `/voice-notes/:voiceNoteId?ticket=...`.
   - **Hapus Akun (`DELETE /api/v1/auth/me`)**: wajib menyertakan body `{"confirm_email"}` (atau `{"email"}`) yang cocok dengan email akun; body kosong ditolak `400`.
   - **Edit Profil & Workspace Parsial**: `PATCH /api/v1/auth/me` dan `PATCH /api/v1/workspaces/:workspaceId` kini parsial (`*string`) sehingga mengedit nama/display_name tidak menghapus `avatar_url` atau `description`.
   - **Owner Guard**: `PATCH /workspaces/:id/members/:userId` menolak `409 last_owner` saat mencoba menurunkan owner terakhir.

2. **Panduan Pemakaian Fitur Baru `v0.4`**:
   - **Lampiran Chat (`F-15`)**: 1-langkah `POST /workspaces/:id/messages/attachment` (`multipart/form-data` `file` maks **10 MiB**, mendukung `image`: PNG/JPEG/GIF/WebP; `document`: PDF/DOCX/XLSX/PPTX/DOC/XLS/PPT/ZIP/TXT/CSV/MD/JSON; `audio`: WebM/OGG/MP4/M4A/MP3/WAV/AAC/FLAC) atau 2-langkah `POST /attachments` → `POST /messages`. Kuota per-workspace: `200` file / `100 MiB`.
   - **Google Forms & Notes (`F-20`)**: `type` pada `POST .../google/files` & `POST .../google/files/link` kini menerima `doc`, `sheet`, `slide`, **`form`** (`preview_url` memakai `/viewform?embedded=true`), dan **`note`** (`?rm=minimal` Docs atau tautan `keep.google.com/u/0/#NOTE/...` yang perlu fallback tombol "Buka di Google" `web_view_url`).
   - **Notifikasi Taskbar Web Push (`F-19`)**: ambil kunci dari `GET /api/v1/notifications/push/vapid-public-key` (`{"public_key"}`), daftarkan `PushManager.subscribe` ke `POST /api/v1/notifications/push/subscribe` (`{"endpoint","keys":{"p256dh","auth"}}`), dan tangani payload push SW (`title`, `body`, `kind`, `workspace_id`, `task_id`, `schedule_id`, `url`, `tag`). WS juga memancarkan event `notification.created`.
   - **Kalender (`F-17`/`F-18`)**: `Schedule` menerima dan mengembalikan field `color`.

## Verifikasi

- Pemeriksaan `git diff --cached` pada `coora-backend@6bc262b` (hanya mengubah `HANDOFF.md` dan `PROGRESS.md`; kode Go tetap pada `455f7d6` yang telah lulus `gofmt`, `go vet ./...`, `go test -race -count=1 ./...` di 12 package uji, serta build `bin/coora-api.exe`).
- Validasi vault dijalankan dengan `python3 tools/check_vault.py` sebelum push.

## Keterbatasan dan handoff

- Setelah `bin/coora-api.exe` terbaru dideploy ke VM Azure dan `CooraAPI` di-restart (`AUTO_MIGRATE=true`), tim `coora-frontend` segera memperbarui pemanggil `/google/oauth/url` (`410`) dan `/auth/google/url` (`410`) serta menambahkan dukungan `confirm_email`, chat attachments, Forms/Notes, dan Service Worker Web Push sesuai `HANDOFF.md` & `ENDPOINT.md` v0.4.
