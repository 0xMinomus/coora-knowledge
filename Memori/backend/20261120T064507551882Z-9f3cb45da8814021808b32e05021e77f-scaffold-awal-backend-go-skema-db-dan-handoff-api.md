# Scaffold awal backend Go, skema DB, dan handoff API

- Waktu UTC: 2026-11-20T06:45:07.551882+00:00
- Area: backend
- Status: selesai lokal di repo coora-backend (belum push/PR; menunggu uji DB/LiveKit/Google live)
- Branch: memory/backend/scaffold-20261120
- Referensi kode: Lokal coora-backend working tree (belum di-commit ke GitHub; go test/vet/build lulus)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Atas arahan Art (penanggung jawab backend), dibuat kerangka awal `coora-backend` dengan keputusan arsitektur:
- **HTTP Framework**: Go (`gin-gonic/gin v1.10.0`)
- **Database**: Supabase PostgreSQL (**non Data API** — koneksi PostgreSQL langsung via `jackc/pgx/v5 v5.5.5` dengan opsi `DB_SIMPLE_PROTOCOL=true` untuk transaction pooler)
- **Autentikasi**: Custom Go Auth (`bcrypt` + access JWT HS256 + refresh token rotasi tersimpan hash SHA-256 di DB; **bukan** Supabase Auth)
- **Real-time**: WebSocket per workspace (`golang.org/x/net/websocket`) + LiveKit JWT signer untuk voice rooms (`voice_sessions` metadata saja)
- **Google Workspace**: Adaptasi PoC `backend.bak/poc-google-embed` (scope `drive.file`, state bertanda tangan HMAC, token terenkripsi AES-256-GCM di tabel `oauth_connections`, endpoint `files.create` + `permissions.create` & tautan file Docs/Sheets/Slides)

Berkas yang dibuat/diperbarui di `coora-backend` (tanpa mengubah `AGENTS.md`):
- `PROGRESS.md` (pelacakan status implemented / in-progress / pending), `ENDPOINT.md` (handoff kontrak `/api/v1` + WS + LiveKit untuk frontend), `README.md`, `.env.example`, `go.mod`, `go.sum`
- Migrasi SQL: `migrations/000001_init.up.sql` & `000001_init.down.sql` (`users`, `refresh_tokens`, `workspaces`, `workspace_members`, `invitations`, `tasks`, `messages`, `schedules`, `schedule_availabilities`, `reminders`, `oauth_connections`, `google_file_links`, `voice_sessions`)
- Paket Go: `cmd/api`, `cmd/migrate`, `internal/{config,db,httputil,auth,workspace,task,chat,schedule,realtime,google,server}`

Catatan penyelarasan setelah membaca commit `54cd4ca` (PR #11) di vault:
- Pada saat worktree dibuat, terlihat keputusan terbaru Andika bahwa **voting jadwal ditolak**, sedangkan **pengingat otomatis + pusat notifikasi** serta **check-in progres & hambatan** masuk scope **Semifinal**, dan tiga paket Final (`Final 1` AI lengkap, `Final 2` template proyek, `Final 3` ekspor laporan) sengaja belum diimplementasikan.
- `schedule_availabilities` sudah terlanjur di-scaffold pada migrasi/handler awal sebelum membaca PR #11; perlu dikonfirmasi apakah dihapus/diabaikan dan dilanjutkan dengan migrasi kedua untuk `notifications` + `task_checkins`.

## Verifikasi

Dijalankan di `coora-backend` setelah seluruh file backend ditulis:
- `gofmt -l .` → bersih (exit 0)
- `go vet ./...` → lulus (exit 0)
- `go test -count=1 -v ./...` → lulus untuk paket yang memiliki unit test:
  - `internal/auth`: `TestAuthLifecycleAndHandlers` (in-memory repo)
  - `internal/google`: `TestParseGoogleFileRef`, `TestEncryptDecryptAndOAuthCreateFileFlow` (mock HTTP Google OAuth/Drive)
  - `internal/realtime`: `TestLiveKitMintRoomToken`, `TestHubBroadcastIsolation`
  - `internal/task`: `TestKanbanTaskCRUDAndOptimisticLock` (in-memory repo)
- `go build ./...` → lulus (exit 0)

Belum diuji / keterbatasan:
- Belum dijalankan terhadap instance Supabase PostgreSQL nyata, LiveKit server nyata, atau Google OAuth live credentials.
- `internal/workspace`, `internal/chat`, dan `internal/schedule` belum memiliki unit test tersendiri (baru terverifikasi kompilasi + `go vet`).

## Keterbatasan dan handoff

- Untuk frontend (Anggra): lihat `ENDPOINT.md` di repo `coora-backend` untuk kontrak `/api/v1`, format error, event WebSocket, alur LiveKit voice token, dan catatan embed Google Docs/Sheets/Slides.
- Langkah backend berikutnya:
  1. Konfirmasi `schedule_availabilities` dan tambah migrasi `000002` untuk `notifications` + `task_checkins` sesuai PR #11 (`54cd4ca`).
  2. Uji `go run ./cmd/migrate` dan `go run ./cmd/api` terhadap `DATABASE_URL` Supabase PostgreSQL nyata.
  3. Commit & push `coora-backend` (tidak dilakukan otomatis di sesi ini).
