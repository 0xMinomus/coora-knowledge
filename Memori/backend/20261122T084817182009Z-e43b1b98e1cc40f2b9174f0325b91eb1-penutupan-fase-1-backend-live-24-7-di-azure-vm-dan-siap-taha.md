# Penutupan fase 1 backend live 24-7 di Azure VM dan siap tahap kedua

- Waktu UTC: 2026-11-22T08:48:17.182009+00:00
- Area: backend
- Status: phase 1 closed / verified live 24/7
- Branch: memory/backend/phase1-complete-20261122
- Referensi kode: `0xMinomus/coora-backend` `main` (`78a3988`, PR #8–#13; binary produksi VM dibuild dari `d89f02e`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T081922852291Z-0e123b97f3c84c93aede53bd57c470b9-deploy-live-backend-di-windows-azure-vm-dengan-https-dan-han]] · [[20261122T083233163200Z-5c3782c083974e7cbca6d9a8d024bdaa-revisi-desain-dari-komentar-andika-aksen-biru-kobalt-kalende]]

## Konteks dan perubahan

Menutup **Tahap 1 (Pre-Deploy + Backend Semifinal)** agar sesi/chat **Tahap 2** dapat langsung melanjutkan tanpa kehilangan konteks infrastruktur, kode, atau keputusan tim:

1. **Infrastruktur Produksi Aktif 24/7 (Windows Azure VM `20.205.4.142`)**:
   - Domain HTTPS/WSS publik: **`https://20-205-4-142.sslip.io`** (Caddy v2.11.9 di `80`/`443` dengan TLS Let's Encrypt otomatis → reverse proxy ke `127.0.0.1:8080`).
   - Azure NSG dan Windows Defender Firewall port `80` & `443` aktif mengizinkan trafik publik.
   - Kedua proses berjalan persisten sebagai Windows Scheduled Tasks (`CooraAPI` dan `CooraCaddy`, `AtStartup`, user `SYSTEM`, `WorkingDirectory=C:\coora`, tanpa batas waktu 72 jam, auto-restart pada kegagalan).
   - `C:\coora\.env` VM telah terisi Supabase PostgreSQL pooler/direct, Google OAuth, secret produksi baru (`JWT_SECRET`, `TOKEN_ENCRYPTION_KEY`, `CRON_SECRET`), dan `LIVEKIT_API_SECRET` (`wss://coora-backend-umbhr137.livekit.cloud`); `https://20-205-4-142.sslip.io/auth/google/callback` sudah didaftarkan di Google Cloud Console. *(Kredensial tidak dicatat di vault/git).*
2. **Keadaan Kode & Database (`coora-backend` @ `78a3988`, `0xMinomus/coora-frontend` @ `fc969ce`)**:
   - Migrasi SQL Supabase `000001`–`000004` sudah diterapkan pada database live.
   - Seluruh modul inti & Semifinal sudah ada di `main`: Google-only Auth (`ALLOW_PASSWORD_AUTH=false`), `GET /api/v1/home` (`F-02`/`F-03`), `GET /api/v1/invitations/preview` (`F-08`/`F-09`), Workspaces/Invitations, Kanban Tasks (`?assignee_id=`, `version` `409`), Check-ins/Blockers, Chat, Schedules/Availabilities (`FR-19`), Automated Deadline Notifications + Cron trigger, Google Workspace OAuth (`drive.file`) + Docs/Sheets/Slides embed links, WebSocket hub (`wss://.../ws`), LiveKit voice signer, `api/openapi.yaml` (`38` paths), `ENDPOINT.md`, dan `HANDOFF.md`.
   - Tidak ada audio voice room maupun isi dokumen Google Docs yang disimpan ke PostgreSQL.

## Verifikasi

Pemeriksaan langsung dari luar VM terhadap service background Task Scheduler + Caddy setelah sesi RDP siap ditutup:
- `curl -s https://20-205-4-142.sslip.io/api/v1/health` → `{"data":{"db":"ok","status":"ok","time":"2026-11-22T08:37:14.7386272Z"},...}` (**200 OK**).
- `curl -s https://20-205-4-142.sslip.io/api/v1/auth/google/url` → **200 OK** dengan `redirect_uri=https%3A%2F%2F20-205-4-142.sslip.io%2Fauth%2Fgoogle%2Fcallback`.
- `curl -s https://20-205-4-142.sslip.io/api/v1/invitations/preview?token=test` → `{"error":{"code":"invalid_invitation","message":"invitation not found",...}}` (memastikan build `d89f02e` aktif di VM).

## Keterbatasan dan handoff

Checklist awal untuk chat **Tahap 2**:
1. **Deploy & integrasi `coora-frontend` (Anggra)**: pakai `HANDOFF.md`, `ENDPOINT.md`, dan `api/openapi.yaml` dengan Base URL `https://20-205-4-142.sslip.io`. Begitu domain Vercel frontend final ditetapkan, perbarui `CORS_ALLOWED_ORIGINS`, `GOOGLE_LOGIN_SUCCESS_REDIRECT`, dan `GOOGLE_OAUTH_SUCCESS_REDIRECT` di `C:\coora\.env` VM, restart task `CooraAPI`, lalu tambahkan origin Vercel tersebut di Google Cloud Console.
2. **Uji E2E nyata setelah FE terhubung**: Google login browser penuh, buat/share Google Docs lewat browser, uji voice LiveKit dua pengguna, WebSocket presence, dan jadwalkan ping cron ke `POST /api/v1/internal/reminders/process` bila diperlukan.
3. **Alur update binary VM bila nanti ada kode Go baru di Tahap 2**: cross-compile `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o ./bin/coora-api.exe ./cmd/api`, jalankan `Stop-ScheduledTask -TaskName CooraAPI`, ganti `C:\coora\coora-api.exe`, lalu `Start-ScheduledTask -TaskName CooraAPI`.
4. **Pekerjaan Tahap 2 & Revisi Desain Terbaru (`coora-knowledge` `c004a67`, PR #30)**:
   - Menambahkan endpoint preferensi notifikasi/zona waktu per pengguna untuk layar baru **`F-23`** (Pengaturan Akun) serta opsi rotasi link undangan untuk **`F-05b`** (cabut link lama saat buat link baru).
   - Klarifikasi tim terkait cakupan E2EE pada teks vs fitur server-side, `schedule_availabilities` cleanup, konfirmasi penghapusan `Final 3` dan jadwal implementasi pasca-semifinal `FR-20`/`FR-21` (kamera & berbagi layar F-16b..d), serta implementasi AI Final Day (`Final 1`–`Final 2`).
