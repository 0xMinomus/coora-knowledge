# Endpoint pratinjau undangan publik untuk F-08 dan F-09

- Waktu UTC: 2026-11-22T07:05:50.872125+00:00
- Area: backend
- Status: verified (coora-backend main)
- Branch: memory/backend/invite-preview-20261122
- Referensi kode: `0xMinomus/coora-backend` PR #11 (`https://github.com/0xMinomus/coora-backend/pull/11`), merge commit `d89f02e`
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T054723352717Z-0e6441a986c84f3b946cf1d71cddd973-final-design-f-01-sampai-f-22-user-flow-lengkap-dan-navigasi]]

## Konteks dan perubahan

Menutup celah backend #1 yang ditemukan pada catatan desain UI Anggra (`F-08` halaman undangan & `F-09` undangan tidak berlaku sebelum pengguna login):

1. **Endpoint Publik `GET /api/v1/invitations/preview?token=<invite_token>` (`internal/workspace`)**:
   - Menghitung `sha256` token, membaca data aman tanpa mengekspos email pribadi target undangan maupun email pengundang:
     `{status: "valid"|"expired"|"revoked"|"accepted", valid: bool, workspace_id, workspace_name, workspace_description, inviter_name, member_count, role, expires_at}`.
   - Jika hash token tidak ditemukan → `404 invalid_invitation`.
2. **Kontrak & Dokumentasi**:
   - Memperbarui `ENDPOINT.md`, `PROGRESS.md`, dan `api/openapi.yaml` (kini `38` paths).
3. **Batas Scope**:
   - Usulan `FR-20` (kamera) dan `FR-21` (berbagi layar) pada `PRD.md` tetap ditahan sesuai aturan PRD (*"jangan dikerjakan sebelum semifinal"*); token LiveKit backend yang sudah ada sebelumnya sudah tidak membatasi `canPublishSources`.

## Verifikasi

- `make -C ./backend/coora-backend check` (`gofmt`, `go vet ./...`, unit test 11 paket termasuk skenario `valid`, `accepted`, `revoked`, `expired`, dan `404` pada `internal/workspace`, `go build ./...`) + validasi YAML `api/openapi.yaml` (`38` paths) → **lulus (exit 0)**.
- `make -C ./backend/coora-backend test-live` (`TestLiveSupabaseSmoke` via pooler `6543`) → **lulus (`4.99s`)**, memverifikasi `GET /api/v1/invitations/preview?token=...` mengembalikan `200 status:"valid"` sebelum diterima dan `200 status:"accepted"` setelah diterima.

## Keterbatasan dan handoff

- **Frontend (`coora-frontend`)**: Layar `F-08` dan `F-09` kini dapat langsung memanggil `GET /api/v1/invitations/preview?token=...` sebelum login.
- **Deployment VPS**: Siap di-build/deploy ke Windows Server Azure VM dengan reverse proxy HTTPS/WSS.
