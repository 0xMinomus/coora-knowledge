# Implementasi login Google-only dan migrasi 000004

- Waktu UTC: 2026-11-21T08:34:30.903493+00:00
- Area: backend
- Status: verified (coora-backend main)
- Branch: memory/backend/google-login-20261121
- Referensi kode: `0xMinomus/coora-backend` PR #8 (`https://github.com/0xMinomus/coora-backend/pull/8`), merge commit `05c2148` (2026-11-21)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261120T094835394545Z-eba3bcd6b598422a9a6c5124663f540b-desain-ui-user-flow-wireframe-design-system-dan-final-berand]]

## Konteks dan perubahan

Menindaklanjuti penyelarasan desain UI Anggra (`F-01` hanya memakai login Google) dan konfirmasi tim bahwa autentikasi memakai **Google Sign-In saja** (tanpa OTP maupun email/password):

1. **Alur Google-Only Auth (`internal/auth`)**:
   - Menambahkan `POST /api/v1/auth/google` (verifikasi `id_token` via Google `tokeninfo`, validasi `aud` terhadap `GOOGLE_CLIENT_ID` dan `email_verified=true`).
   - Menambahkan alur OAuth2 browser: `GET /api/v1/auth/google/url`, `GET /api/v1/auth/google/start` (`302` ke Google), callback bersama `GET /auth/google/callback` (dan alias `/api/v1/auth/google/callback`) yang memilah state login vs state koneksi Drive, membuat kode sekali pakai (`google_login_codes`, TTL 5 menit), lalu redirect ke `GOOGLE_LOGIN_SUCCESS_REDIRECT?code=...` (dengan sanitasi open-redirect terhadap `CORS_ALLOWED_ORIGINS` dan origin default), serta `POST /api/v1/auth/google/exchange` untuk menukar `code` menjadi JWT akses & refresh token.
   - Menambahkan flag `ALLOW_PASSWORD_AUTH` (default `false` di `internal/config`, `.env.example`, dan `.env` lokal): saat `false`, `POST /api/v1/auth/register` dan `POST /api/v1/auth/login` mengembalikan `403 auth_method_disabled`.
2. **Migrasi Database (`000004_google_auth`)**:
   - Membuat `users.password_hash` nullable dengan default `''`, menambah kolom `google_sub` (`UNIQUE` partial index saat non-empty) dan `auth_provider` (default `'google'`), serta membuat tabel `google_login_codes` (`token_hash`, `user_id`, `expires_at`, `used_at`).
3. **Dokumentasi & Scope yang Ditunda**:
   - Memperbarui `ENDPOINT.md`, `PROGRESS.md`, dan `README.md` di `coora-backend`.
   - Fitur AI (`Final 1`–`Final 3`) tetap ditahan sampai diminta khusus. Pemilihan hosting stateful & kredensial LiveKit produksi dibahas pada tahap berikutnya.

## Verifikasi

Seluruh pemeriksaan dijalankan setelah edit final pada branch PR #8 dan lulus:
- `make -C ./backend/coora-backend check` (`gofmt -w .`, `go vet ./...`, `go test -count=1 ./...` di 9 paket termasuk `TestGoogleLoginFlowsAndPasswordDisabled`, `go build ./...`) → **lulus (exit 0)**.
- `make -C ./backend/coora-backend migrate` → **`applied migrations: [000004_google_auth]`** ke Supabase PostgreSQL live via `DIRECT_URL`.
- `make -C ./backend/coora-backend test-live` (`TestLiveSupabaseSmoke` via Supabase pooler port `6543`, `ALLOW_PASSWORD_AUTH=false`) → **lulus (6.52s)**: memverifikasi `/auth/register` & `/auth/login` mengembalikan `403`, `/auth/google/url` `200`, `UpsertGoogleUser` + `/auth/google/exchange` single-use (`200` lalu `401`), `/me`, `/refresh`, serta smoke test end-to-end workspace, Kanban, Google link, chat, schedule, notification, check-in, `voice/active`, dan `ws/online`.

## Keterbatasan dan handoff

- **Frontend (`coora-frontend`)**: Siap mengintegrasikan tombol Google Sign-In (`F-01`) menggunakan `POST /api/v1/auth/google` (`id_token`) atau redirect `/api/v1/auth/google/start` → `/auth/google/exchange`.
- **Masih terbuka**:
  - Endpoint agregasi lintas workspace untuk `F-03 Beranda` jika diperlukan tim frontend.
  - Uji browser end-to-end Google OAuth callback dengan `GOOGLE_REDIRECT_URL` domain produksi/lokal serta penyediaan hosting stateful (`Dockerfile`) + kredensial LiveKit Cloud.
