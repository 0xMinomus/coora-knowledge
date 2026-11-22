# Deploy live backend di Windows Azure VM dengan HTTPS dan HANDOFF frontend

- Waktu UTC: 2026-11-22T08:19:22.852291+00:00
- Area: backend
- Status: verified live (Azure VM + coora-backend main)
- Branch: memory/backend/azure-live-handoff-20261122
- Referensi kode: `0xMinomus/coora-backend` PR #12 (`https://github.com/0xMinomus/coora-backend/pull/12`), merge commit `c396670`
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T054723352717Z-0e6441a986c84f3b946cf1d71cddd973-final-design-f-01-sampai-f-22-user-flow-lengkap-dan-navigasi]] · [[20261122T070550872125Z-3fe8f0fd8cab44e3bbcc160ac0aa8de8-endpoint-pratinjau-undangan-publik-untuk-f-08-dan-f-09]]

## Konteks dan perubahan

Backend `coora-backend` kini berjalan secara stateful dan publik over HTTPS/WSS di Windows Server Azure VM (`20.205.4.142`), serta dokumen handoff integrasi frontend telah disiapkan:

1. **Deploy Live Stateful (`https://20-205-4-142.sslip.io`)**:
   - Menjalankan `coora-api.exe` (`cmd/api` terhubung langsung ke Supabase PostgreSQL pooler `6543`) di port `8080`, di depan reverse proxy **Caddy** (`80`/`443` dengan sertifikat Let's Encrypt otomatis untuk `20-205-4-142.sslip.io`).
   - Azure NSG dan Windows Defender Firewall port `80` & `443` telah dibuka.
   - REST API + WebSocket hub (`wss://20-205-4-142.sslip.io/api/v1/workspaces/:workspaceId/ws`) berjalan bersama dalam satu host selalu aktif.
2. **Panduan Integrasi Frontend (`HANDOFF.md` di `coora-backend`)**:
   - Memetakan langsung layar desain **`F-01` s/d `F-22`** ke endpoint backend (termasuk `GET /api/v1/auth/google/start`, `POST /api/v1/auth/google/exchange`, `POST /api/v1/auth/google`, `GET /api/v1/home`, `GET /api/v1/invitations/preview`, `PATCH /tasks/:id` dengan `version` `409`, `checkins`, `voice/token`, `google/files`, dan WebSocket keepalive `"ping"`).
   - Memperbarui `ENDPOINT.md` (v0.3), `PROGRESS.md`, `README.md`, dan `api/openapi.yaml` dengan host produksi aktif `https://20-205-4-142.sslip.io`.

## Verifikasi

- `curl -fsS https://20-205-4-142.sslip.io/api/v1/health` → **HTTP `200`**: `{"data":{"db":"ok","status":"ok","time":"2026-11-22T08:15:45.8711984Z"},...}`.
- `curl -fsS https://20-205-4-142.sslip.io/api/v1/auth/google/url` → **HTTP `200`**, mengembalikan `auth_url` Google OAuth dengan `redirect_uri=https://20-205-4-142.sslip.io/auth/google/callback`.
- `api/openapi.yaml` tervalidasi YAML (`38` paths) sebelum merge PR #12.

## Keterbatasan dan handoff

- **Operasional VM**: Pastikan `coora-api.exe` dan `caddy.exe` dijalankan sebagai background service / Windows Task Scheduler agar tidak ikut berhenti saat sesi RDP ditutup, serta pastikan `LIVEKIT_API_SECRET` sudah terisi di `.env` VM dan `https://20-205-4-142.sslip.io/auth/google/callback` terdaftar di Google Cloud Console.
- **Koordinasi `coora-frontend` (Anggra)**: Gunakan `HANDOFF.md` dan `ENDPOINT.md`; konfirmasi URL Vercel final frontend agar ditambahkan ke `CORS_ALLOWED_ORIGINS` dan `GOOGLE_LOGIN_SUCCESS_REDIRECT` di VM.
- **Belum diuji live**: klik login Google browser end-to-end penuh ke callback produksi, pembuatan file Google Drive lewat browser, voice WebRTC join nyata ke LiveKit Cloud, serta integrasi E2E dengan Flutter Web.
