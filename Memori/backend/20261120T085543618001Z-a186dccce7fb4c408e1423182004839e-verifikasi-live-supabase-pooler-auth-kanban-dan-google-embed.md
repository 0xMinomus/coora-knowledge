# Verifikasi live Supabase pooler auth kanban dan Google embed

- Waktu UTC: 2026-11-20T08:55:43.618001+00:00
- Area: backend
- Status: terverifikasi terhadap instance Supabase PostgreSQL live; PR kode #3 merged ke coora-backend/main
- Branch: memory/backend/supabase-live-20261120
- Referensi kode: https://github.com/0xMinomus/coora-backend/pull/3 (merge commit `0e4b421`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Melanjutkan scaffold awal (`coora-backend` PR #2), konfigurasi environment lokal dihubungkan ke Supabase PostgreSQL (non Data API) memakai dua jalur standar:
- `DATABASE_URL`: transaction-mode pooler (`pgbouncer=true`, simple protocol aktif otomatis pada `internal/db/postgres.go`).
- `DIRECT_URL`: session-mode pooler untuk menjalankan migrasi SQL (`cmd/migrate` dan `-migrate`).

Perubahan di `coora-backend`:
- `internal/db/postgres.go`: membersihkan parameter query `pgbouncer=true` agar diterima `pgxpool` dan otomatis mengaktifkan `QueryExecModeSimpleProtocol`.
- `internal/config/config.go`, `cmd/migrate/main.go`, `cmd/api/main.go`: mendukung `DIRECT_URL` untuk migrasi.
- `internal/google/model.go` & `repository.go`: menambahkan `preview_url` (`/preview` read-only fallback lintas browser) di samping `embed_url` (`/edit`) dan `web_view_url`.
- `PROGRESS.md`, `ENDPOINT.md`, `README.md`: menandai fitur real-time (WebSocket hub & LiveKit voice) sebagai **TODO / non-Vercel** karena tidak berjalan di serverless Vercel dan bukan prioritas tahap awal.
- `internal/server/live_smoke_test.go`: uji smoke end-to-end berpenjaga `RUN_LIVE_DB_TEST=1` (membersihkan data uji via `t.Cleanup`).

`.env` lokal berisi kredensial disimpan secara lokal dan diabaikan Git (`.gitignore`), tidak ikut di-commit atau disimpan di vault.

## Verifikasi

Dijalankan pada commit `65fc369` (sebelum merge menjadi `0e4b421`):
- `go run ./cmd/migrate` via `DIRECT_URL` Supabase session pooler → berhasil menerapkan `000001_init`.
- `RUN_LIVE_DB_TEST=1 go test -v ./internal/server -run TestLiveSupabaseSmoke` (3,08 detik) via `DATABASE_URL` transaction pooler → **PASS**:
  - `GET /api/v1/health` (`db: "ok"`)
  - Auth: register 2 akun, login, `/auth/me`, refresh token rotation
  - Workspace & isolasi: buat workspace, non-member ditolak `403`, buat & terima undangan
  - Kanban board: create task, update status/position/assignee, konflik versi `409 Conflict`
  - Google Workspace file links: simpan & baca ulang tautan Docs, Sheets, dan Slides (`embed_url`, `preview_url`, `web_view_url`)
- `gofmt -w .`, `go vet ./...`, `go test -count=1 ./...`, `go build ./...` → seluruhnya lulus.

Belum diuji pada sesi ini:
- Google OAuth live create-file ke Drive API (masih menunggu `GOOGLE_CLIENT_ID`/`SECRET`).
- LiveKit server nyata & WebSocket multi-client (ditandai TODO non-Vercel).

## Keterbatasan dan handoff

- Untuk frontend (Anggra): endpoint REST Auth, Workspace, Invitations, Kanban Tasks, dan Google File Links (`embed_url` + `preview_url` + `web_view_url`) sudah siap diuji terhadap Supabase PostgreSQL live; rujukan di `ENDPOINT.md` repo `coora-backend`.
- Tindak lanjut backend berikutnya: tambah migrasi `000002` + modul Semifinal untuk notifikasi/pengingat otomatis dan check-in progres/hambatan sesuai keputusan PR #11 (`54cd4ca`).
