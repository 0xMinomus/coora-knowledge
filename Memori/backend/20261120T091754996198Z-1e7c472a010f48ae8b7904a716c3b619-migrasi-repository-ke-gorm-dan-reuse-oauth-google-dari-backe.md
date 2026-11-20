# Migrasi repository ke GORM dan reuse OAuth Google dari backend bak

- Waktu UTC: 2026-11-20T09:17:54.996198+00:00
- Area: backend
- Status: selesai dan terverifikasi live Supabase PostgreSQL; PR kode #4 merged ke coora-backend/main
- Branch: memory/backend/gorm-oauth-20261120
- Referensi kode: https://github.com/0xMinomus/coora-backend/pull/4 (merge commit `6f9949a`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

1. **Migrasi ke GORM (non Data API)**:
   - Atas arahan Art, seluruh layer akses database di `coora-backend` dipindahkan dari raw `pgxpool` ke **GORM** (`gorm.io/gorm v1.25.12` + `gorm.io/driver/postgres v1.5.11`) dengan `PreferSimpleProtocol` agar kompatibel dengan transaction pooler Supabase (`?pgbouncer=true`).
   - Seluruh 7 repository (`auth`, `workspace`, `task`, `chat`, `schedule`, `google`, `realtime.VoiceRepository`) dan runner migrasi (`internal/db/migrate.go`) kini memakai `*gorm.DB`, dengan custom `pgTextArray` untuk kolom `tasks.labels` (`TEXT[]`).

2. **Reuse Google OAuth Client & Drive API dari `backend.bak/poc-google-embed`**:
   - Logika Drive API (`drive.file`, `files.create`, `permissions.create` tanpa `sendNotificationEmail`) sudah diadaptasi di `internal/google/service.go`.
   - Kredensial `GOOGLE_CLIENT_ID` dan `GOOGLE_CLIENT_SECRET` dari `.env` lokal `backend.bak/poc-google-embed` dapat dipakai kembali (disalin hanya ke `.env` lokal yang diabaikan Git).
   - Ditambahkan route alias `GET /auth/google/callback` di `internal/server/router.go` (sejajar dengan `/api/v1/google/oauth/callback`) agar redirect URI yang sudah terdaftar dari PoC lama (`http://localhost:8080/auth/google/callback`) langsung cocok tanpa harus membuat OAuth client baru.

## Verifikasi

Dijalankan setelah migrasi GORM & penambahan alias OAuth:
- `gofmt -l .`, `go vet ./...`, `go test -count=1 ./...`, `go build ./...` → lulus.
- `go run ./cmd/migrate` (`DIRECT_URL` Supabase) → `database already up to date`.
- `RUN_LIVE_DB_TEST=1 go test -v ./internal/server -run TestLiveSupabaseSmoke` (3,59 detik) → **PASS** terhadap Supabase PostgreSQL live via GORM (`health`, `register`, `login`, `me`, `refresh`, `workspace`, `invitations`, `tasks` + optimistic lock `409`, `google/files/link` + `google/oauth/status` + `google/oauth/url`).

Belum diuji:
- Browser flow login Google Drive API live untuk `POST /workspaces/:id/google/files` (akan berjalan dengan akun Google test user saat server dijalankan lokal).

## Keterbatasan dan handoff

- Untuk menjalankan backend lokal dengan OAuth `backend.bak`: jalankan `go run ./cmd/api` di `coora-backend` (port `8080`) dan pastikan akun Google penguji masuk daftar Test Users di OAuth consent screen Google Cloud Console yang sama.
- Tidak ada secret/kredensial yang masuk ke repo maupun vault.
