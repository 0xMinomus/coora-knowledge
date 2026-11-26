# HANDOFF.md — Universal Backend Handoff (`coora-backend` v0.4)

Terakhir diperbarui: **2026-11-26** · Repo Backend: `0xMinomus/coora-backend` (`main` @ `0a0418e`) · Host Produksi: `https://20-205-4-142.sslip.io` · Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [ENDPOINT.md](ENDPOINT.md) · [PROGRESS.md](PROGRESS.md) · [README.md](README.md)

> **Aturan File Ini**: Ini adalah **satu-satunya file `HANDOFF.md` universal** untuk koordinasi backend → frontend & deployment (hanya berisi kondisi/command aktif dan hal-hal yang **belum/sedang** perlu diadaptasi di `coora-frontend`; item yang sudah selesai diimplementasi di frontend tidak lagi ditumpuk di sini).

---

## 1. Kondisi Live & Command Deployment (Azure VM + Supabase)

- **Build Biner Windows Terbaru**: `bin/coora-api.exe` (`GOOS=windows GOARCH=amd64`, mencakup migrasi `000001`–`000007` + hardening Web Push SSRF & chat upload `413` hint).
- **Langkah Update Server di Azure VM**:
  1. Hentikan task/service `CooraAPI` di Windows Azure VM.
  2. Timpa `C:\coora\coora-api.exe` dengan `bin/coora-api.exe` terbaru.
  3. Pastikan env VM produksi menyetel:
     - `ALLOW_PASSWORD_AUTH=false`
     - `HOST=127.0.0.1`
     - `AUTO_MIGRATE=true` *(otomatis menjalankan migrasi `000006` & `000007` via `DIRECT_URL` saat startup)*
     - `JWT_SECRET` minimal 32 byte & `TOKEN_ENCRYPTION_KEY` terisi
  4. Jalankan kembali `CooraAPI`.
- **Supabase Dashboard**: Matikan **Data API (`PostgREST`)** / hapus skema `public` dari Exposed Schemas (`RLS` sudah aktif via migrasi `000006` dan backend mengakses PostgreSQL langsung via GORM).

---

## 2. Breaking Changes v0.4 (Wajib Diadaptasi `coora-frontend`)

1. **Google Drive OAuth (`F-06`) — `/google/oauth/url` Dihapus (`410 Gone`)**:
   - Panggil `POST /api/v1/google/oauth/ticket` (`Authorization: Bearer <access_token>`) → dapat `{"ticket","start_url","expires_in":120}`.
   - Buka tab/window baru (**jangan** di dalam `iframe`) ke:
     `https://20-205-4-142.sslip.io` + `start_url` (`/api/v1/google/oauth/start?ticket=<ticket>`).
2. **Google Sign-In Redirect (`F-01`) — `/auth/google/url` Dihapus (`410 Gone`)**:
   - Gunakan `GET /api/v1/auth/google/start?redirect_to=<URL_CALLBACK_FE>&code_challenge=<S256_CHALLENGE>&code_challenge_method=S256` (simpan `code_verifier` di `sessionStorage`).
   - Di halaman callback, panggil `POST /api/v1/auth/google/exchange` dengan `{"code", "code_verifier"}` (`code` 1x pakai, TTL 5 menit).
3. **WebSocket & Streaming Media (`POST /api/v1/auth/ws-ticket`)**:
   - Panggil `POST /api/v1/auth/ws-ticket` (Bearer) → `{"ticket","expires_in":30}`, lalu konek `wss://20-205-4-142.sslip.io/api/v1/workspaces/:workspaceId/ws?ticket=<ticket>`.
   - Fallback `?token=` masih menyala **sementara** agar live build lama tidak langsung putus, dan akan dihapus setelah frontend bermigrasi ke `?ticket=`.
4. **Hapus Akun (`DELETE /api/v1/auth/me` — `F-23b`)**:
   - Wajib menyertakan body JSON `{"confirm_email": "<email_akun>"}` (atau `{"email": "<email_akun>"}`); body kosong ditolak `400`. Masih mengembalikan `409 sole_owner` bila masih menjadi satu-satunya owner workspace beranggota > 1.
5. **Edit Profil & Workspace Parsial + Guard Role**:
   - `PATCH /api/v1/auth/me` & `PATCH /api/v1/workspaces/:workspaceId` memakai field parsial (`*string`): mengubah `display_name` tidak lagi menghapus `avatar_url`, dan mengubah `name` workspace tidak menimpa `description`.
   - `PATCH /api/v1/workspaces/:workspaceId/members/:userId` menolak `409 last_owner` jika menurunkan owner terakhir.
6. **Filter Notifikasi**: `GET /api/v1/notifications?workspace_id=<uuid>` memvalidasi `workspace_id` harus UUID valid (`400 validation_error`).

---

## 3. Perbaikan Error Chat & Fitur Baru Belum Terintegrasi Frontend

### A. Error Upload Foto & Dokumen di Chat (`F-15` — Hapus Jalur Inline 512 KB)
- **Penyebab error live di chat (`channel or content exceeds maximum length` & `JSON message exceeds 64 KiB; ...`)**:
  - Frontend masih mengirim file chat sebagai *inline* base64 JSON ke `POST /messages` (yang dibatasi JSON **64 KiB** dan teks `content` **4000 rune**).
- **Yang harus dipakai di `coora-frontend`** (`multipart/form-data`, maks **10 MiB** per lampiran, kuota **200 file / 100 MiB** per workspace):
  - **1-Langkah (disarankan)**: `POST /api/v1/workspaces/:workspaceId/messages/attachment`
    - Field `file` *(alias `attachment`, `image`, `document`, `audio` diterima)*, opsional `channel` (default `"general"`), `content`, `reply_to_id`.
  - **2-Langkah**: `POST .../attachments` → ambil `data.id` → `POST .../messages` JSON `{"channel":"general","message_type":"image"|"document"|"audio","attachment_id":"<id>","content":"..."}`.
  - Tipe valid (dicek magic bytes): `image` (JPEG/PNG/GIF/WebP — `.svg`/HTML ditolak `400`), `document` (PDF/DOCX/XLSX/PPTX/DOC/XLS/PPT/ZIP/TXT/CSV/MD/JSON), `audio` (WebM/OGG/MP4/M4A/MP3/WAV/AAC/FLAC). Voice note tetap maks 5 MiB.
  - Render lampiran/audio dari `attachment_url` / `audio_url` memakai `?ticket=<ws_ticket>` (`POST /api/v1/auth/ws-ticket`) atau `Authorization: Bearer` via `fetch` → `Blob URL`.

### B. Google Forms & Google Notes (`F-20`) + Keep-Alive Iframe
- `POST /api/v1/workspaces/:workspaceId/google/files` mendukung `type`: `doc`, `sheet`, `slide`, **`form`**, **`note`**.
- `POST .../google/files/link` mendukung URL Google Docs/Sheets/Slides, **Google Forms** (`/forms/d/...` & `/forms/d/e/...`), dan **Google Keep Notes** (`https://keep.google.com/u/0/#NOTE/...`).
- UI: pakai `preview_url` (`/viewform?embedded=true`) untuk mengisi Google Form di `iframe`; untuk `note` pakai `embed_url`/`preview_url` (`?rm=minimal`) dan tombol fallback `web_view_url` ("Buka di Google") untuk Keep.
- Pertahankan DOM `<iframe>` yang sudah dibuka dengan `IndexedStack`/`Offstage` (per `fileId + previewMode`) agar tidak menumpuk pengunjung "Anonim", dan pastikan `web/vercel.json` **tidak** menyetel `COEP`/`COOP`.

### C. Push Notifikasi Taskbar OS via Web Push (`F-19`)
1. Ambil VAPID key: `GET /api/v1/notifications/push/vapid-public-key` → `{"public_key"}`.
2. Subscribe via Service Worker `PushManager.subscribe` lalu kirim ke `POST /api/v1/notifications/push/subscribe` (`{"endpoint","keys":{"p256dh","auth"}}`).
   - `endpoint` wajib **`https://` publik** (HTTP/localhost/IP privat/IMDS ditolak `400`).
   - Maks **20 perangkat** per akun (`409 push_quota_exceeded`); endpoint milik akun lain ditolak `409 push_endpoint_conflict`.
3. Bentuk JSON yang diterima Service Worker di event `push`:
   ```json
   {
     "title": "Andika (#general)",
     "body": "Pesan baru",
     "kind": "chat_message",
     "workspace_id": "uuid",
     "task_id": "",
     "schedule_id": "",
     "url": "/workspaces/uuid",
     "tag": "chat:uuid"
   }
   ```
4. Test via `POST /api/v1/notifications/push/test`; hapus saat logout via `DELETE /api/v1/notifications/push/subscribe` (`{"endpoint"}`). WebSocket juga memancarkan `notification.created`.

### D. Warna Jadwal Kalender (`F-17b`/`F-18`)
- `Schedule.color` (string maks 32 karakter) didukung di `POST`/`PATCH .../schedules` (shared per jadwal workspace).

---

## 4. Jawaban Atas Permintaan/Celah di Memori Frontend (Belum Ada di Backend)

- **Ganti Foto Profil (`F-23c`)**: `PATCH /api/v1/auth/me` menerima URL `http://`/`https://` pada `avatar_url` secara parsial, namun **belum ada endpoint upload biner avatar khusus maupun kolom `google_avatar_url` terpisah** (jangan kirim `data:image/...` base64 ke `PATCH /auth/me`).
- **Link Undangan Permanen (`F-05c`)**: `POST .../invitations` masih membatasi `expires_in_hours` pada **1–720 jam** (maks 30 hari, default 72 jam) dengan `expires_at NOT NULL`; cabut manual lewat `DELETE .../invitations/:invitationId`.
- **AI Final Day (`F-30`–`F-32`) & Kamera/Screen Share (`FR-20`, `FR-21`)**: belum diimplementasikan di backend.
