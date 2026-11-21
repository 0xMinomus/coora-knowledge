# Penyempurnaan WebSocket presence voice leave dan Dockerfile

- Waktu UTC: 2026-11-21T08:14:33.226931+00:00
- Area: backend
- Status: selesai dan terverifikasi unit/E2E TCP WebSocket + live Supabase PostgreSQL; PR kode #7 merged ke coora-backend/main
- Branch: memory/backend/realtime-docker-20261121
- Referensi kode: https://github.com/0xMinomus/coora-backend/pull/7 (merge commit `20211bc`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Setelah membaca catatan frontend PR #17 (`ba50c49`) dan catatan proposal PM (`191cae8`–`acc86d0`), dilakukan penyempurnaan modul real-time dan kesiapan container stateful di `coora-backend` agar dapat langsung dijalankan begitu server stateful tersedia:

1. **WebSocket Presence & Event Lifecycle (`internal/realtime/hub.go`, `handler.go`)**:
   - Menambahkan event awal `ws.connected` berisi `online_user_ids` saat client terhubung, broadcast `presence.updated` saat user masuk/keluar, serta endpoint `GET /api/v1/workspaces/:workspaceId/ws/online`.
2. **Multi-user Voice Room Tracking (`migrations/000003_voice_participants`, `internal/realtime/livekit.go`)**:
   - Menambahkan tabel `voice_participants` agar keluar dari voice (`POST /api/v1/workspaces/:workspaceId/voice/leave`) hanya mengeluarkan pemanggil dan baru menutup `voice_sessions` ketika peserta terakhir keluar (`voice.participant_joined`, `voice.participant_left`, `voice.session_ended`).
   - `GET .../voice/active` dan `POST .../voice/token` kini menyertakan daftar `participants`.
3. **Kesiapan Deploy Container Stateful (`Dockerfile`, `.dockerignore`, `cmd/api/main.go`, `Makefile`)**:
   - Menambahkan `Dockerfile` multi-stage (`coora-api`), `AUTO_MIGRATE=true` pada `cmd/api/main.go`, dan target `make docker-build`.

Catatan keputusan terbuka dari frontend PR #17 (`ba50c49`) juga dicatat pada `PROGRESS.md` `coora-backend`:
- Konflik desain login Google (`F-01`) vs Custom Go Auth email/password saat ini (perlu keputusan Art & Andika).
- Kebutuhan endpoint agregasi lintas workspace untuk beranda `F-03` (Tugasmu, Jadwal terdekat, Butuh perhatian, progres % workspace).

## Verifikasi

- `make check` (`gofmt`, `go vet ./...`, `go test -count=1 ./...` seluruh 9 paket termasuk `TestRealWebSocketAndMultiUserVoiceLifecycle` via real TCP `httptest.NewServer` + `websocket.Dial`, `go build ./...`) → **PASS**.
- `make migrate` (`000003_voice_participants`) dan `make test-live` (`TestLiveSupabaseSmoke` termasuk `voice/active` & `ws/online`, 6,42 detik) → **PASS** terhadap Supabase PostgreSQL live.

Belum diuji:
- Build image via `docker build` dan koneksi ke server LiveKit nyata (`LIVEKIT_URL`/`KEY`/`SECRET` masih kosong di `.env`).

## Keterbatasan dan handoff

- Untuk menjalankan fitur real-time penuh, cukup deploy `coora-backend` memakai `Dockerfile` ke host stateful (Railway/Render/Fly.io/Cloud Run/VPS) + isi kredensial LiveKit Cloud.
- Tindak lanjut berikutnya bersama tim: putuskan konflik login Google (`F-01`) dan endpoint agregasi beranda (`F-03`) dari catatan frontend PR #17 (`ba50c49`).
