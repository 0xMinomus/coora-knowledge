# Aktifkan CORS Vercel coora-workspace dan auth testing sementara

- Waktu UTC: 2026-11-24T07:19:26.035187+00:00
- Area: backend
- Status: verified live (Azure VM + coora-backend main)
- Branch: memory/backend/vercel-cors-temp-auth-20261124
- Referensi kode: `0xMinomus/coora-backend` PR #14 (`https://github.com/0xMinomus/coora-backend/pull/14`, `5db0937`); `0xMinomus/coora-frontend` `main` (`add154d`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261123T073805980858Z-1602a3885d3644668a9057d37948b414-web-app-coora-login-username-dan-versi-statis-vercel]] · [[20261122T084817182009Z-e43b1b98e1cc40f2b9174f0325b91eb1-penutupan-fase-1-backend-live-24-7-di-azure-vm-dan-siap-taha]]

## Konteks dan perubahan

Menyelaraskan konfigurasi Azure VM (`https://20-205-4-142.sslip.io`) dengan aplikasi frontend `coora-frontend` (`add154d`) pada domain produksi **`https://coora-workspace.vercel.app`** tanpa recompile biner Go:

1. **Pembaruan Runtime `C:\coora\.env` di VM Azure (+ restart task `CooraAPI`)**:
   - Menambahkan `https://coora-workspace.vercel.app` (tanpa trailing slash) ke `CORS_ALLOWED_ORIGINS`.
   - Mengarahkan `GOOGLE_OAUTH_SUCCESS_REDIRECT` dan `GOOGLE_LOGIN_SUCCESS_REDIRECT` ke `https://coora-workspace.vercel.app/`.
   - Mengaktifkan **`ALLOW_PASSWORD_AUTH=true` sementara untuk user testing** agar form login username+sandi (`<username>@coora.invalid` → `POST /api/v1/auth/register` dan `POST /api/v1/auth/login`) di `coora-frontend` dapat langsung bekerja. Kebijakan akhir tetap kembali ke Google-only (`ALLOW_PASSWORD_AUTH=false`) setelah fase testing selesai.
2. **Pembaruan Handoff Frontend (`HANDOFF.md` & `PROGRESS.md` di `coora-backend`)**:
   - Mendokumentasikan kesiapan CORS Vercel, status sementara `ALLOW_PASSWORD_AUTH=true` → target Google-only, serta instruksi agar frontend me-rebuild & deploy ulang `https://coora-workspace.vercel.app` **tanpa** `--dart-define=COORA_DEMO=true`.

## Verifikasi

Pengujian langsung dari luar VM setelah pembaruan `C:\coora\.env` dan restart `CooraAPI`:
- `curl -fsS https://20-205-4-142.sslip.io/api/v1/health` → **HTTP `200`** (`db: ok`, `status: ok`).
- `OPTIONS /api/v1/auth/login` dengan `Origin: https://coora-workspace.vercel.app` → **HTTP/2 `204`** dengan header `access-control-allow-origin: https://coora-workspace.vercel.app` dan `access-control-allow-credentials: true`.
- `POST /api/v1/auth/login` dengan kredensial uji → **HTTP `401`** `invalid_credentials` (mengonfirmasi endpoint login aktif, tidak lagi `403 auth_method_disabled`).

## Keterbatasan dan handoff

- **Frontend (`coora-frontend`)**: build Vercel saat ini masih berjalan dengan `COORA_DEMO=true` sampai Anggra men-deploy ulang versi non-demo ke `https://coora-workspace.vercel.app`.
- **Google Cloud Console**: pastikan `https://coora-workspace.vercel.app` ditambahkan pada *Authorized JavaScript origins*.
- **Pengingat sebelum final**: kembalikan `ALLOW_PASSWORD_AUTH=false` di `C:\coora\.env` (restart `CooraAPI`) dan kembalikan layar login FE ke alur Google-only.
