# Remediasi Audit Keamanan BE-01 sampai BE-09

- Waktu UTC: 2026-11-25T13:42:04.062202+00:00
- Area: backend
- Status: selesai; merged ke `0xMinomus/coora-backend` `main` via PR #20 (`23be410`)
- Branch: memory/backend/security-audit-remediation-20261125
- Referensi kode: 0xMinomus/coora-backend#20 (`23be410`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Audit keamanan source-code pada `0xMinomus/coora-backend` (`ce5e7cb`) ditindaklanjuti pada PR #20 (`23be410`) dengan tetap menjaga kompatibilitas frontend produksi `https://www.coora.tech/` (termasuk izin Google Drive `type=anyone` untuk embed iframe sesuai keputusan tim sebelumnya dan endpoint `/google/oauth/url` lintas-origin):

1. **BE-01 (Account Takeover Password -> Google Merge)**: `internal/auth/repository.go` & `service.go` kini menghapus `password_hash`, menyetel `auth_provider = 'google'`, dan mencabut `refresh_tokens` lama dalam transaksi saat akun non-Google ditautkan ke Google Sign-In; endpoint login password menolak akun yang `auth_provider != "local"`.
2. **BE-02 & BE-05 (OAuth CSRF & Session Binding)**: Migrasi `migrations/000006_security_rls_and_oauth_nonces.up.sql` menambahkan tabel `oauth_used_nonces` untuk single-use replay prevention pada `auth` Google Sign-In dan `google` Drive OAuth. Alur `/auth/google/start` dan `/google/oauth/start` terikat cookie `HttpOnly`/`SameSite=Lax`; `/google/oauth/url` menjaga kompatibilitas `withCredentials=false` dengan nonce sekali pakai, `login_hint`, serta penolakan `ErrGoogleEmailMismatch` bila email akun Google Drive berbeda dari identitas login Google Coora; `VerifyGoogleIDToken` memvalidasi claim `iss`.
3. **BE-03 (Revokasi Sesi, WebSocket, & Undangan)**: Ditambahkan `auth.ActiveAuth` (`internal/auth/middleware.go`) untuk invalidasi status user aktif (`IsUserActive`), `realtime.Hub.EvictUser` / `EvictWorkspace` / `EvictAllForUser`, penghapusan `voice_participants` saat anggota dihapus (`workspace/repository.go`), pencabutan `invitations` buatan user saat `DeleteAccount`, serta penghapusan hook WebSocket & cache saat akun/anggota/workspace dihapus.
4. **BE-04 (Cross-Tenant Reminder/Notification IDOR)**: `schedule/repository.go` memvalidasi `reminders.target_id` berada di `workspace_id` yang sama (`ErrReminderTargetNotFound`); `notification/repository.go` memfilter `LEFT JOIN tasks` dan `LEFT JOIN schedules` serta `CancelTaskReminders` dengan `workspace_id`.
5. **BE-06 (DoS, Validasi Audio, Batas Input, & Timeout)**: Rate limiting per-IP (`internal/httputil/ratelimit.go`) pada rute auth & preview undangan, `MaxBodyBytesMiddleware(64 KiB)` untuk JSON, redaksi query sensitif (`token`, `code`, `state`) di log Gin (`internal/server/router.go`), pembatasan frame WebSocket `4096` byte & validasi `Origin`, verifikasi magic bytes wajib pada semua tipe MIME `chat_voice_notes` plus kuota per-workspace (`100` file / `50 MiB`) & pembersihan yatim >1 jam, batas panjang teks + `httputil.IsSafeURLOrText` untuk `avatar_url`/`location_or_link`, serta `ReadTimeout`/`IdleTimeout` di `cmd/api/main.go`.
6. **BE-07 (RBAC Workspace)**: `POST /voice/end` dan `GET /invitations` dibatasi khusus `owner`; `DELETE /google/files/:fileId` dibatasi ke `owner` atau pengunggah file; undangan terbuka (`email == ""`) dipaksa memakai role `member`.
7. **BE-08 & BE-09 (Info Leak & Auth/Runtime Hardening)**: Error init Vercel (`api/index.go`) dan upstream/DB di auth/google disanitasi ke log internal; `messages.reply_to_id` diverifikasi berada di `workspace_id` yang sama; sandi >72 byte ditolak dengan `400 validation_error` sebelum `bcrypt`; `TrustedProxies`, header keamanan (`nosniff`, `DENY`, `no-referrer`, `CSP`), user non-root `Dockerfile`, dan migrasi `000006` (`ENABLE ROW LEVEL SECURITY` pada tabel publik) ditambahkan.

## Verifikasi

- `gofmt -s -w .`: lulus di seluruh paket `coora-backend`.
- `go vet ./...`: lulus tanpa error.
- `go test -race -count=1 ./...`: seluruh paket yang memiliki test (`auth`, `chat`, `checkin`, `google`, `home`, `notification`, `realtime`, `schedule`, `server`, `task`, `workspace`) **lulus semua** setelah edit terakhir; paket `api`, `cmd/api`, `cmd/migrate`, `config`, `db`, `httputil`, `migrations` tidak memiliki file test unit (`[no test files]`).
- `GOOS=windows GOARCH=amd64 go build -o bin/coora-api.exe ./cmd/api`: berhasil membangun biner Windows terbaru dari commit `main` `23be410`.

## Keterbatasan dan handoff

- **Deployment VM & Migrasi `000006`**: Operator perlu menjalankan migrasi SQL `000006_security_rls_and_oauth_nonces.up.sql` terhadap Supabase PostgreSQL, meng-upload ulang biner `bin/coora-api.exe`, serta memastikan env produksi menggunakan `JWTSecret >= 32` byte dan `TOKEN_ENCRYPTION_KEY` terisi bila Google OAuth aktif.
- **NEEDS VALIDATION (Infrastruktur Live)**: Pemeriksaan port/bind `HOST=127.0.0.1` di belakang reverse proxy VM Azure, pembatasan `ALLOW_PASSWORD_AUTH=false` di produksi, pemeriksaan Supabase Data API (`PostgREST`) & `service_role` key, serta pengecekan berkala rotasi kredensial berada di luar lingkup modifikasi kode dan harus divalidasi langsung pada dashboard/VM terkait.
