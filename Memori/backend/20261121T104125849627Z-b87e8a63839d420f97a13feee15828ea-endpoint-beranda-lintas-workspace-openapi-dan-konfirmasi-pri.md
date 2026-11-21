# Endpoint Beranda lintas workspace OpenAPI dan konfirmasi privasi audio

- Waktu UTC: 2026-11-21T10:41:25.849627+00:00
- Area: backend
- Status: verified (coora-backend main)
- Branch: memory/backend/beranda-openapi-20261121
- Referensi kode: `0xMinomus/coora-backend` PR #9 (`7e2ec52`, template `.env.example` Render/Vercel) & PR #10 (`https://github.com/0xMinomus/coora-backend/pull/10`, merge commit `57aba8f`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261120T094835394545Z-eba3bcd6b598422a9a6c5124663f540b-desain-ui-user-flow-wireframe-design-system-dan-final-berand]]

## Konteks dan perubahan

Menyelesaikan kebutuhan Semifinal backend yang masih terbuka di [[TRD]] dan catatan desain UI Anggra (`F-02`/`F-03`, `ba50c49`), serta mendokumentasikan batas penyimpanan audio & enkripsi saat ini untuk dikonfirmasi bersama tim:

1. **Endpoint Agregasi Beranda Lintas Workspace (`internal/home` → `GET /api/v1/home`)**:
   - Mengembalikan `onboarding` (checklist 4 langkah `F-02`: `has_workspace`, `has_invited_member`, `google_connected`, `has_task`), `workspaces` (ringkasan + `progress_percent` 0–100 + `open_blockers` + `active_voice_count`), `my_tasks` lintas workspace terurut `overdue` → `due_soon` → `upcoming` → `none`, `upcoming_schedules`, `active_voice_sessions`, `needs_attention` (blocker terbuka + task overdue), dan `unread_notifications`.
   - Mendukung query opsional `?include_completed=true`.
2. **Filter `assignee_id` pada Task Workspace (`internal/task`)**:
   - `GET /api/v1/workspaces/:workspaceId/tasks` kini mendukung `?assignee_id=<uuid|me>` selain `?status=`.
3. **Kontrak HTTP OpenAPI (`api/openapi.yaml`)**:
   - Menambahkan spesifikasi OpenAPI 3.0.3 (`37` paths) di `api/openapi.yaml` sesuai rekomendasi [[TRD]], lengkap dengan pembaruan `ENDPOINT.md`, `PROGRESS.md`, `README.md`, dan `.env.example` (konvensi URL Render/Vercel tanpa kredensial nyata).
4. **Kejelasan Privasi, Penyimpanan Data, Audio, & E2EE**:
   - **Zero permanent audio storage**: Voice room mengirim audio via LiveKit WebRTC (DTLS-SRTP + TLS) dan **tidak pernah menyimpan rekaman audio di PostgreSQL atau disk**; `voice_participants` hanya menyimpan daftar peserta aktif sementara. (Untuk AI Final Day nanti, audio tetap ephemeral di RAM buffer backend lalu auto-purge).
   - **Isi file Google Workspace**: Dokumen Docs/Sheets/Slides tetap disimpan di Google Drive pengguna (`google_file_links` di Supabase hanya menyimpan URL/ID/metadata).
   - **Enkripsi & Hash yang sudah aktif**: Transport TLS (`HTTPS`/`WSS` + WebRTC), enkripsi AES-256-GCM di DB untuk token OAuth (`oauth_connections`), dan SHA-256 hash untuk `refresh_tokens`, `invitations`, dan `google_login_codes`.

## Verifikasi

Seluruh pemeriksaan dijalankan pada kode PR #10 dan lulus:
- `make -C ./backend/coora-backend check` (`gofmt`, `go vet ./...`, `go test -count=1 ./...` di seluruh 11 paket teruji termasuk `internal/home` dan `internal/task`, `go build ./...`) + validasi YAML `api/openapi.yaml` (`37` paths) → **lulus (exit 0)**.
- `make -C ./backend/coora-backend test-live` (`TestLiveSupabaseSmoke` via Supabase pooler port `6543`) → **lulus (`5.00s`)**, memverifikasi `GET /api/v1/workspaces/:wsId/tasks?assignee_id=me` (`200`) dan `GET /api/v1/home` (`200`) terhadap data live Supabase PostgreSQL.

## Keterbatasan dan handoff

- **Pertanyaan terbuka untuk dikonfirmasi tim (`Andika` / `Abilian` / `Anggra`)**:
  - Jika *"end-to-end encryption"* yang dimaksud adalah *client-side E2EE* di mana server pun tidak bisa membaca isi teks chat/task di DB, maka fitur server-side (pengingat deadline, filter/agregasi tugas `GET /api/v1/home`, serta ringkasan AI Final Day) perlu didefinisikan ulang agar jelas field mana yang dienkripsi client vs diproses server.
- **Deployment & uji browser/live lanjutan**: deploy ke Render memakai `Dockerfile` di `coora-backend` + konfirmasi URL final Render/Vercel + isi `LIVEKIT_API_SECRET` serta uji klik browser OAuth & voice room nyata.
- Paket Final (`Final 1`–`Final 3`) tetap ditunda sampai diminta khusus / Final Day.
