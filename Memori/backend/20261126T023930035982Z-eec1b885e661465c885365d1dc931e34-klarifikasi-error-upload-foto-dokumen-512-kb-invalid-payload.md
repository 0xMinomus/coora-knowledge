# Klarifikasi error upload foto dokumen 512 KB invalid payload dan tindak lanjut memori frontend

- Waktu UTC: 2026-11-26T02:39:30.035982+00:00
- Area: backend
- Status: selesai; pushed ke `0xMinomus/coora-backend` `main` (`3ea42db`)
- Branch: memory/backend/chat-upload-handoff-20261126
- Referensi kode: `0xMinomus/coora-backend@3ea42db` (`HANDOFF.md` §6, `internal/chat/handler.go`, `internal/chat/handler_test.go`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T122541484665Z-562c61d3788c4f438e91fee2a7e12063-revisi-desain-anggra-hapus-akun-link-permanen-warna-jadwal-t]] · [[20261122T123224490549Z-00d040e81b6941a58582d2d645342d04-ganti-foto-profil-di-pengaturan-akun-tidak-lagi-wajib-mengik]]

## Konteks dan perubahan

Investigasi error UI saat mengirim lampiran di chat (`"Inline chat file limit is currently 512 KB. Larger files (up to 150 MB) require a backend file upload endpoint."` serta `"invalid JSON payload"` saat mencoba mengirim foto/dokumen) serta peninjauan ulang celah dari catatan `Memori/frontend/`:

1. **Akar Masalah Upload Foto & Dokumen (`F-15`) — Sisi Frontend + Diagnostik `413` Backend**:
   - Pesan batas **`512 KB` / `150 MB`** berasal dari workaround *inline file* di frontend (mengirim file secara *inline*/base64 dalam JSON ke `POST /messages` karena asumsi belum ada endpoint upload backend).
   - Backend membatasi seluruh request non-multipart (`application/json`) sebesar **64 KiB** melalui `httputil.MaxBodyBytesMiddleware(64<<10)` (`internal/server/router.go:53`), `content` maks `4000` rune, dan JSON `message_type: "image"|"document"|"audio"` mewajibkan `attachment_id` UUID. Ketika frontend mengirim JSON > 64 KiB, `http.MaxBytesReader` memotong pembacaan stream sehingga memicu `400 validation_error: "invalid JSON payload"`.
   - **Solusi untuk `coora-frontend` (ditulis di `coora-backend/HANDOFF.md` §6)**: hapus jalur inline 512 KB dan beralih ke endpoint **`multipart/form-data`** backend (`POST /api/v1/workspaces/:workspaceId/messages/attachment` 1-langkah atau `POST .../attachments` → `POST .../messages` 2-langkah). Batas ukuran aktual di backend adalah **10 MiB** per lampiran (`image`, `document`, `audio`) dengan kuota **200 file / 100 MiB** per workspace (voice note tetap 5 MiB; file `.svg`/HTML ditolak demi keamanan XSS).
   - **Perbaikan di `coora-backend` (`3ea42db`)**: `internal/chat/handler.go` kini mendeteksi `*http.MaxBytesError` saat JSON binding dan mengembalikan **`413 payload_too_large`** dengan pesan eksplisit mengarahkan pemanggil ke endpoint `multipart/form-data` (`/attachments` atau `/messages/attachment`).

2. **Tindak Lanjut Atas Celah di Catatan `Memori/frontend/`**:
   - **Ganti Foto Profil (`F-23c`)**: `PATCH /api/v1/auth/me` menerima partial update `{"avatar_url": "https://..."}` tanpa menimpa `display_name`, tetapi **belum** memiliki endpoint upload biner foto profil khusus maupun kolom `google_avatar_url` terpisah. Jangan mengirim `data:image/...` base64 ke `PATCH /auth/me` (ditolak `IsSafeURLOrText` / batas 64 KiB).
   - **Link Undangan Permanen (`F-05c`)**: `POST /workspaces/:id/invitations` masih membatasi `expires_in_hours` pada rentang **1–720 jam** (maks 30 hari, default 72 jam) dan kolom DB `expires_at TIMESTAMPTZ NOT NULL`; pencabutan manual tersedia via `DELETE .../invitations/:invitationId`. Link benar-benar permanen belum tersedia.
   - **Warna Jadwal (`F-17b`/`F-18`)**: field `color` (`string`, maks 32 karakter) pada `Schedule` sudah tersedia bersama per jadwal di `POST`/`PATCH .../schedules`.

## Verifikasi

- `gofmt -s -w .`, `go vet ./...`, dan `go test -race -count=1 ./...` di `coora-backend`: lulus seluruh 12 package uji (`auth`, `chat` termasuk `TestOversizedInlineJSONReturnsPayloadTooLargeHint`, `checkin`, `google`, `home`, `notification`, `realtime`, `schedule`, `server`, `task`, `webpush`, `workspace`).
- Rebuild biner Windows `bin/coora-api.exe` (`16M`) selesai di commit `3ea42db`.
- Pemeriksaan vault dengan `python3 tools/check_vault.py` sebelum push ke `main`.

## Keterbatasan dan handoff

- Copy ulang `bin/coora-api.exe` ke Azure VM dan restart `CooraAPI`.
- Agen/tim `coora-frontend` perlu menghapus upload *inline JSON 512 KB* dan memakai `POST /workspaces/:id/messages/attachment` (atau `/attachments`) dengan `multipart/form-data`, serta memperhatikan batas `10 MiB`, larangan `data:` URI pada `avatar_url`, dan batas maksimal `720` jam pada `expires_in_hours`.
