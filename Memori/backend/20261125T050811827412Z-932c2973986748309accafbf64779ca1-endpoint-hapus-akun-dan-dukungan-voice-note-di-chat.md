# Endpoint hapus akun dan dukungan voice note di chat

- Waktu UTC: 2026-11-25T05:08:11.827412+00:00
- Area: backend
- Status: merged ke `coora-backend` `main`; `bin/coora-api.exe` siap disalin ke VM Azure (`AUTO_MIGRATE=true` akan menerapkan migrasi `000005`)
- Branch: memory/backend/account-delete-voice-notes-20261125
- Referensi kode: `0xMinomus/coora-backend` PR #19 (`https://github.com/0xMinomus/coora-backend/pull/19`, commit `ce5e7cb`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T122541484665Z-562c61d3788c4f438e91fee2a7e12063-revisi-desain-anggra-hapus-akun-link-permanen-warna-jadwal-t]]

## Konteks dan perubahan

Menambahkan dua kapabilitas yang sebelumnya belum tersedia di `coora-backend`:

1. **Hapus Akun (`DELETE /api/v1/auth/me` — `F-23` / `F-23b`)**:
   - Menolak `409 sole_owner` bila pengguna masih menjadi satu-satunya `owner` di workspace dengan anggota lebih dari satu (sesuai rancangan UI `F-23b`).
   - Menghapus workspace solo tempat pengguna menjadi satu-satunya anggota (berantai via `ON DELETE CASCADE`).
   - Menghapus keanggotaan, kehadiran voice, availability jadwal, notifikasi, token OAuth Google Drive, kode login Google, merevokasi `refresh_tokens`, melepas assignee tugas (`assignee_id = NULL`), lalu melakukan **soft-delete + anonymize PII** pada tabel `users` (`deleted_at = NOW()`, `email = deleted-<id>@deleted.coora.invalid`, `google_sub = NULL`, `display_name = "Akun Dihapus"`). Riwayat pesan/tugas di workspace bersama tetap utuh tanpa pelanggaran foreign key, sementara email & `google_sub` lama bebas didaftarkan ulang.
   - Mendukung body konfirmasi email opsional (`{"email"}` / `{"confirm_email"}`) maupun request `DELETE` tanpa body.

2. **Voice Note di Chat (`internal/chat/`, migrasi `000005_account_delete_and_voice_notes`)**:
   - Menyimpan blob audio di tabel `chat_voice_notes` (maks **5 MiB**, durasi hingga **600000 ms**, MIME tervalidasi & dinormalisasi: `audio/webm`, `ogg`, `mp4/m4a`, `mpeg/mp3`, `wav`, `aac`, `flac`, termasuk `video/webm` dari browser `MediaRecorder` + deteksi magic bytes).
   - Mendukung alur **2-langkah** (`POST /workspaces/:id/voice-notes` → `POST /workspaces/:id/messages` JSON `message_type: "voice_note"`, `voice_note_id`) **dan 1-langkah multipart** (`POST /workspaces/:id/messages/voice-note` atau `POST /workspaces/:id/messages` multipart), serta broadcast WS `chat.message_created`.
   - Endpoint stream `GET /workspaces/:id/voice-notes/:voiceNoteId` mendukung header `Authorization: Bearer` maupun query `?token=` dan byte-range (`http.ServeContent` `206 Partial Content`) untuk kompatibilitas tag `<audio>` di Flutter Web.
   - Menghapus pesan voice note via `DELETE /messages/:messageId` turut membersihkan baris `chat_voice_notes` terkait.

## Verifikasi

- `gofmt -w internal/` dan `go vet ./...` → lulus tanpa peringatan.
- `go test -count=1 ./...` → **PASS** seluruh 11 package dengan unit test (`internal/auth` mencakup `TestDeleteAccountAndSoleOwnerGuard`, `internal/chat` mencakup `TestChatVoiceNotesUploadSendAndStream`, `checkin`, `google`, `home`, `notification`, `realtime`, `schedule`, `server`, `task`, `workspace`).
- `GOOS=windows GOARCH=amd64 go build -o bin/coora-api.exe ./cmd/api` → **PASS**.
- `yaml.safe_load(api/openapi.yaml)` → **valid**.
- `gh pr merge 19 --repo 0xMinomus/coora-backend --squash --delete-branch --match-head-commit 1e989a28c6254f05261e203dfb9db448ff0f8925` → **Merged ke `main` (`ce5e7cb`)**.

## Keterbatasan dan handoff

- **VM Azure**: hentikan `CooraAPI`, timpa `C:\coora\coora-api.exe` dengan `bin/coora-api.exe` terbaru, lalu jalankan kembali (`AUTO_MIGRATE=true` otomatis menjalankan migrasi `000005`).
- **Frontend (`coora-frontend`)**: siap menghubungkan tombol Hapus akun (`DELETE /api/v1/auth/me`) di `account_page.dart` dan perekam/pemutar voice note di `chat_page.dart` sesuai pembaruan `ENDPOINT.md` & `HANDOFF.md` di repo `coora-backend`.
- Belum diuji terhadap PostgreSQL live Supabase sesudah migrasi `000005` diterapkan di VM.
