# Perbaikan Terpadu Backend, Chat Attachment, Google Forms Notes, dan Taskbar Web Push

- Waktu UTC: 2026-11-26T02:20:10.425965+00:00
- Area: backend
- Status: selesai; pushed ke `0xMinomus/coora-backend` `main` (`455f7d6`)
- Branch: memory/backend/unified-remediation-attachments-push-20261126
- Referensi kode: `0xMinomus/coora-backend@455f7d6`
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Menyelesaikan rencana perbaikan terpadu Prioritas 1–3 beserta fitur tambahan untuk integrasi `coora-frontend`:

1. **Bug Profil Reset PP & Username (`PATCH /api/v1/auth/me`) + Hardening Auth & OAuth (`BE-01`/`BE-02`/`BE-05`)**:
   - `PATCH /api/v1/auth/me` kini memakai field `*string` (`DisplayName *string`, `AvatarURL *string`), sehingga mengubah `display_name` tidak lagi menimpa `avatar_url` menjadi kosong (dan sebaliknya); `UpsertGoogleUser` ikut menyinkronkan perubahan email aman saat match `google_sub` tanpa menghapus kustomisasi `display_name`/`avatar_url`.
   - Rotasi `refresh_token` dibuat atomik (`ConsumeRefreshToken` `FOR UPDATE` + `RowsAffected == 1`) disertai `family_id` & `family_expires_at` (30 hari) untuk replay detection.
   - `DELETE /api/v1/auth/me` mewajibkan `confirm_email` / `email` cocok dengan email akun (menolak `{}` kosong).
   - Alur OAuth browser (`BE-02` & `BE-05`): `/auth/google/start` mendukung PKCE (`code_challenge_method=S256` + verifikasi `code_verifier` pada `/exchange`) dengan TTL login code 5 menit dan cookie binding wajib; Google Drive OAuth memakai `POST /api/v1/google/oauth/ticket` + `GET /api/v1/google/oauth/start?ticket=...` yang menyetel cookie `coora_oauth_drive` wajib (endpoint `/auth/google/url` dan `/google/oauth/url` deprecated `410 Gone`), serta pengecekan `ErrGoogleEmailMismatch` untuk semua akun non-`@coora.invalid`. Ditambah `POST /api/v1/auth/ws-ticket` (tiket sekali pakai 30 detik untuk WS dan media).
   - Memperbaiki leak `resp.Body.Close()` pada `fetchEmail`.

2. **WebSocket Hub, Workspace, Kanban, Schedule, Check-in, Notifications, & Efisiensi**:
   - `internal/realtime/hub.go`: menghilangkan race `send on closed channel` dengan `sendMu` + `closed` per klien, menutup `c.conn` saat writer error, serta menghapus dead method `ConnectionCount`.
   - `internal/realtime`: `issueVoiceToken` mengambil `display_name` dari DB (`GetUserByID`, fallback `"Member"`), index unik aktif `idx_voice_sessions_active_ws`, dan `RemoveParticipant` / `DeleteRoom` LiveKit Twirp saat kick / hapus workspace / end room.
   - `internal/workspace`: `PATCH /workspaces/:workspaceId` memakai `*string` sehingga tidak menghapus `description` saat edit nama, mengembalikan `my_role`, membungkus last-owner guard `FOR UPDATE` pada `UpdateMemberRole` & `RemoveMember`, serta membersihkan `tasks.assignee_id` & `schedule_availabilities` saat anggota keluar.
   - `internal/notification`: `POST /notifications/read-all` menolak JSON rusak (`400`); `internal/checkin` mendukung reset `coordinator_note` & `resolved_at`, status `"none"`, dan `DedupKey` unik per resolusi; `internal/schedule` menambah `Schedule.color` dan mengosongkan `sent_at` saat status reminder bukan `sent`; `internal/task` memindahkan filter `assignee_id` ke SQL `WHERE` & memicu `OnTaskAssigned` hanya bila assignee berubah; validasi UUID via `httputil.RequireUUID`; `IsSafeURLOrText` membersihkan control chars (`\t`, `\n`, dll.); optimasi `home.loadWorkspaces` CTE & `LIMIT` pada endpoint list; pembaruan `ENDPOINT.md`, `api/openapi.yaml`, `README.md`, serta `.github/workflows/ci.yml`.

3. **Fitur Baru (`migrations/000007_security_fixes_attachments_google_push.up.sql`)**:
   - **Chat Attachments (Foto, Dokumen, Audio)**: tabel `chat_attachments` + kolom pesan `attachment_*` (`message_type` mendukung `image`, `document`, `audio`, `voice_note`, `text`); endpoint `POST /attachments`, `POST /messages/attachment`, `POST /messages` multipart terpadu, dan `GET /attachments/:attachmentId` dengan validasi magic bytes & kuota per-workspace (`200` file / `100 MiB`).
   - **Google Forms & Google Notes**: `google_file_links.file_type` diperluas ke `'doc'`, `'sheet'`, `'slide'`, `'form'`, `'note'` (`EmbedURL`/`PreviewURL` mendukung `/viewform?embedded=true`, `?rm=minimal`, dan tautan `keep.google.com`).
   - **Push Notifikasi Taskbar**: paket `internal/webpush` (pure Go stdlib RFC 8291 `aes128gcm` + RFC 8292 VAPID ES256) dengan keypair VAPID otomatis tersimpan di `app_settings` bila belum disetel di env, tabel `push_subscriptions`, endpoint `GET /notifications/push/vapid-public-key`, `POST`/`DELETE /notifications/push/subscribe`, `POST /notifications/push/test`, dispatch otomatis dari `notification.Service.Notify` + `chat` pesan baru, dan broadcast WS `notification.created`.

## Verifikasi

- `gofmt -s -w .`, `go vet ./...`, dan `go test -race -count=1 ./...`: **seluruh paket yang memiliki test (`auth`, `chat`, `checkin`, `google`, `home`, `notification`, `realtime`, `schedule`, `server`, `task`, `webpush`, `workspace`) lulus tanpa failure** setelah edit terakhir.
- `GOOS=windows GOARCH=amd64 go build -trimpath -ldflags="-s -w" -o bin/coora-api.exe ./cmd/api`: berhasil membangun biner Windows `16 MiB` dari commit `455f7d6`.

## Keterbatasan dan handoff

- **Deployment VM**: copy `bin/coora-api.exe` ke Azure VM dan restart; karena `AUTO_MIGRATE=true` menggunakan `DIRECT_URL`, migrasi `000006` & `000007` otomatis berjalan tanpa perlu membuka SQL Editor Supabase secara manual.
- **Handoff ke `coora-frontend`**: baca `ENDPOINT.md` v0.4 & `api/openapi.yaml` terbaru untuk mengintegrasikan `/auth/google/start` (PKCE S256), `POST /google/oauth/ticket` + `/google/oauth/start?ticket=...`, `POST /auth/ws-ticket`, `confirm_email` pada `DELETE /auth/me`, upload & render attachment chat (`image`, `document`, `audio`), pilihan `form`/`note` di Google Embed, dan Service Worker Web Push (`/notifications/push/*`).
