# Implementasi notifikasi deadline check-in progres dan unit test penuh

- Waktu UTC: 2026-11-20T09:39:34.556457+00:00
- Area: backend
- Status: selesai dan terverifikasi live Supabase PostgreSQL; PR kode #5 merged ke coora-backend/main
- Branch: memory/backend/notif-checkins-20261120
- Referensi kode: https://github.com/0xMinomus/coora-backend/pull/5 (merge commit `3d40503`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Mengimplementasikan sisa fitur Semifinal non-realtime sesuai scope yang disetujui pada PR #11 (`54cd4ca`) tanpa ketergantungan LiveKit maupun WebSocket (stateless REST, siap jalan termasuk di Vercel/Vercel Cron):

1. **Migrasi `000002_notifications_and_checkins`**:
   - Tabel `notifications` dengan kunci unik `(user_id, dedup_key)` agar retry cron/sync tidak pernah menduplikasi notifikasi.
   - Tabel `task_checkins` untuk progres 0–100%, flag `has_blocker`/`needs_help`, status `none|open|acknowledged|resolved`, serta `coordinator_note` dan `resolved_by`/`resolved_at`.
2. **Pusat Notifikasi & Pengingat Deadline Otomatis (`internal/notification`)**:
   - `GET /api/v1/notifications`, `PATCH .../read`, `POST .../read-all`
   - `POST /api/v1/workspaces/:workspaceId/notifications/sync-deadlines` & `POST /api/v1/internal/reminders/process` (`X-Cron-Secret`)
   - Otomatis melewati tugas `completed`, menyesuaikan `dedup_key` saat `due_at` berubah, membatalkan reminder pending saat task selesai/berubah deadline (`internal/server/hooks.go`), serta mengirim notifikasi penugasan task.
3. **Check-in Progres & Hambatan (`internal/checkin`)**:
   - `GET/POST /api/v1/workspaces/:workspaceId/tasks/:taskId/checkins`, `GET .../checkins/blockers`, `PATCH .../checkins/:checkinId` (owner follow-up/resolve).
   - Otomatis membuat notifikasi `blocker_reported` saat hambatan dibuka dan `blocker_resolved` saat diselesaikan koordinator.
4. **Unit Test Lengkap**:
   - Menambahkan unit test untuk `workspace`, `chat`, `schedule`, `notification`, dan `checkin` sehingga seluruh 9 paket domain memiliki unit test.

## Verifikasi

- `gofmt -l .`, `go vet ./...`, `go build ./...` → lulus.
- `go test -count=1 -v ./...` → seluruh 9 paket domain lulus (`auth`, `chat`, `checkin`, `google`, `notification`, `realtime`, `schedule`, `task`, `workspace`).
- `go run ./cmd/migrate` (`DIRECT_URL` Supabase) → menerapkan `000002_notifications_and_checkins`.
- `RUN_LIVE_DB_TEST=1 go test -v ./internal/server -run TestLiveSupabaseSmoke` (6,06s) → **PASS** terhadap Supabase PostgreSQL live (termasuk chat, schedule, sync deadline idempoten, blocker check-in & follow-up, dan read-all notifikasi).

Belum diuji:
- Browser OAuth flow Google Drive API live dan integrasi Flutter Web (`coora-frontend`).
- Real-time WS/LiveKit tetap ditandai TODO (non-Vercel).

## Keterbatasan dan handoff

- Untuk frontend (Anggra): kontrak endpoint baru tersedia di `ENDPOINT.md` repo `coora-backend` (§7A dan §7B).
- Paket Final (`Final 1`–`Final 3`) tetap belum diimplementasikan sesuai aturan Final Day.
