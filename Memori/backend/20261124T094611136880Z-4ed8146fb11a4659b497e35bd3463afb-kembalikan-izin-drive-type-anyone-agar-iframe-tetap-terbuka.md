# Kembalikan izin Drive type anyone agar iframe tetap terbuka

- Waktu UTC: 2026-11-24T09:46:11.136880+00:00
- Area: backend
- Status: merged ke `coora-backend` `main`; biner `bin/coora-api.exe` siap dikopas ke VM Azure
- Branch: memory/backend/restore-drive-anyone-20261124
- Referensi kode: `0xMinomus/coora-backend` PR #17 (`https://github.com/0xMinomus/coora-backend/pull/17`, commit `01c2bba`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261124T092139416151Z-f0a1c136871948dbb2f198d41ca29258-undangan-multi-use-dan-sharing-google-drive-per-email-anggot]]

## Konteks dan perubahan

Pada pengujian nyata oleh rekan tim setelah PR #16, membatasi Drive hanya ke `type: "user"` (tanpa `type: "anyone"`) menyebabkan layar anggota di dalam `iframe` ditolak Google dengan permintaan **"login ke akun google anda"**, karena Google Drive API hanya mengatur izin file tetapi tidak dapat melakukan auto-login sesi Google ke dalam `<iframe>` browser.

Oleh karena itu melalui PR #17:
1. **Dikembalikan `type: "anyone"`** pada `CreateWorkspaceFile` (`internal/google/service.go`, tanpa `sendNotificationEmail`), sehingga `iframe` Google Docs/Sheets/Slides tetap dapat dimuat oleh seluruh anggota di Coora.
2. **Tetap dipertahankan undangan multi-use** dari PR #16 (`email == ''` pada `internal/workspace/repository.go`), sehingga link undangan X hari tetap aktif untuk banyak anggota.

## Verifikasi

- `go test -count=1 ./...` → **PASS** seluruh 11 package dengan unit test (`auth`, `chat`, `checkin`, `google`, `home`, `notification`, `realtime`, `schedule`, `server`, `task`, `workspace`).
- `GOOS=windows GOARCH=amd64 go build -o bin/coora-api.exe ./cmd/api` → **PASS**, menghasilkan `bin/coora-api.exe` siap salin ke `C:\coora\coora-api.exe`.
- `gh pr merge 17 --repo 0xMinomus/coora-backend --squash --delete-branch --match-head-commit 1e2f8a551541dfb28408d1a1265cbef34e3d4736` → **Merged ke `0xMinomus/coora-backend` `main` (`01c2bba`)**.

## Keterbatasan dan handoff

- **Operasional VM Azure**: matikan task `CooraAPI`, timpa `C:\coora\coora-api.exe` dengan `bin/coora-api.exe` hasil build terbaru, lalu jalankan kembali `CooraAPI`.
- **Perilaku iframe**: pengguna yang browsernya tidak mengirim cookie Google ke `iframe` tetap tampil sebagai tamu anonim kecuali mereka klik `Sign in` / **Buka di Google** atau memakai Chrome non-Incognito dengan third-party cookies aktif.
