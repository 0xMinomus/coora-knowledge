# Undangan multi-use dan sharing Google Drive per email anggota

- Waktu UTC: 2026-11-24T09:21:39.416151+00:00
- Area: backend
- Status: merged ke `coora-backend` `main`; menunggu rebuild `coora-api.exe` di VM Azure
- Branch: memory/backend/reusable-invites-user-drive-20261124
- Referensi kode: `0xMinomus/coora-backend` PR #16 (`https://github.com/0xMinomus/coora-backend/pull/16`, commit `ad4ecf9`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261124T084647310558Z-82f361db9ae7420fb4b2bc3d288872b7-handoff-fix-coep-google-docs-iframe-dan-diagnosis-token-live]]

## Konteks dan perubahan

1. **Link Undangan Multi-Use (`internal/workspace/`)**:
   - Sebelumnya `AcceptInvitation` menandai `accepted_at = NOW()` untuk semua undangan sehingga link terbuka (`email == ''`) langsung mati setelah dipakai 1 orang walaupun `expires_at` masih X hari ke depan.
   - Diperbaiki pada `internal/workspace/repository.go`: link terbuka (`email == ''`) tidak mengisi `accepted_at`/`accepted_by`, sehingga tetap berstatus `"valid"` (`PreviewInvitation`) dan aktif (`Invitation.isActive`) untuk beberapa anggota sampai `expires_at` habis atau dicabut (`RevokeInvitation`). Undangan bertarget `email` spesifik tetap bersifat single-use.
2. **Google Drive Sharing per Member Email (`internal/google/`, `internal/server/app.go`)**:
   - Diperhatikan pada tangkapan layar produksi bahwa iframe Google Docs/Sheets/Slides menampilkan tombol **"Login"** / **"Sign in"** serta ikon publik **"Bagikan"** (`type: anyone`), sehingga pengguna tanpa cookie sesi Google di dalam iframe masuk sebagai **"Anonymous"**.
   - `CreateWorkspaceFile` (`internal/google/service.go`) kini tidak lagi memanggil izin `type: "anyone"`, melainkan membagikan izin `type: "user"` (`sendNotificationEmail=false`) per email Google anggota workspace (`oauth_connections.google_email` / `users.email`, melewati creator dan akun `@coora.invalid`), dengan `SharedAnyone = false`.
   - Ditambahkan `ShareWorkspaceFilesWithMember` lewat `workspace.NewHandlerWithHook` di `internal/server/app.go` untuk membagikan (best-effort) file Google workspace yang sudah ada kepada anggota baru saat menerima undangan.

## Verifikasi

- `go test -v ./internal/workspace/... ./internal/google/...` → **PASS** (`TestWorkspaceRBACAndInvitations`, `TestParseGoogleFileRef`, `TestEncryptDecryptAndOAuthCreateFileFlow`).
- `go test ./...` → **PASS** seluruh 11 package yang memiliki file test (`auth`, `chat`, `checkin`, `google`, `home`, `notification`, `realtime`, `schedule`, `server`, `task`, `workspace`).
- `go build ./cmd/api ./cmd/migrate` → **PASS**.
- `gh pr merge 16 --repo 0xMinomus/coora-backend --squash --delete-branch --match-head-commit 8888c05ccd8b34462b3797039eb22056afc77b95` → **Merged ke `0xMinomus/coora-backend` `main` (`ad4ecf9`)**.
- Belum di-rebuild ke biner Windows `C:\coora\coora-api.exe` di VM Azure.

## Keterbatasan dan handoff

- **Konsekuensi `type: user` di iframe**: karena izin anonim (`type: anyone`) dihapus, bila browser tetap memblokir third-party cookie Google di dalam `iframe` (tombol `Login`/`Sign in` masih tampil di dalam iframe), Google tidak mengizinkan buka/edit anonim di iframe — pengguna perlu mengizinkan third-party cookie untuk `https://coora.tech` di Chrome/Chromium atau mengklik **"Buka di Google"** agar masuk memakai sesi Google asli mereka.
- **Deploy VM Azure**: tarik commit `main` terbaru (`ad4ecf9`), rebuild `coora-api.exe`, dan restart task `CooraAPI`.
