# Tambahan Makefile entrypoint Vercel dan tuning pooler GORM

- Waktu UTC: 2026-11-20T15:18:11.073780+00:00
- Area: backend
- Status: selesai dan terverifikasi live Supabase PostgreSQL; PR kode #6 merged ke coora-backend/main
- Branch: memory/backend/makefile-vercel-20261120
- Referensi kode: https://github.com/0xMinomus/coora-backend/pull/6 (merge commit `3317a8b`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Menyiapkan tooling lokal dan opsi deploy cepat REST API stateless ke Vercel (sementara fitur real-time WebSocket & LiveKit tetap menunggu host stateful/LiveKit):
- `internal/server/app.go`: mengekstrak `server.NewApp` agar wiring router + GORM tidak terduplikasi antara `cmd/api/main.go` dan `api/index.go`.
- `api/index.go` & `vercel.json`: entrypoint Vercel Go Serverless (`Handler`) dengan `sync.Once` cold-start init dan rewrite `/(.*)` → `/api/index.go`.
- `Makefile`: target `help`, `run`, `run-migrate`, `migrate`, `build`, `test`, `test-live` (`-timeout 60s`), `vet`, `fmt`, `check`, `vercel-dev`, `vercel-deploy`, `clean`.
- `internal/db/postgres.go`: mengaktifkan `SkipDefaultTransaction: true` dan `PrepareStmt: false` pada `gorm.Config` serta `ConnMaxLifetime=5m`/`ConnMaxIdleTime=2m` untuk mencegah round-trip transaksi berlebih atau hang di transaction pooler Supabase (`:6543?pgbouncer=true`).

## Verifikasi

- `make check` (`gofmt`, `go vet ./...`, `go test -count=1 ./...` seluruh 9 paket, `go build ./...`) → lulus.
- `python3 -m json.tool vercel.json` → valid JSON.
- `make test-live` (`RUN_LIVE_DB_TEST=1 go test -timeout 60s -v ./internal/server -run TestLiveSupabaseSmoke`) → **PASS** dalam **7,10 detik** terhadap Supabase PostgreSQL live (waktu `sync-deadlines` turun dari ~18s menjadi ~0,29s setelah `SkipDefaultTransaction: true`).

Belum diuji:
- `vercel dev` / `vercel --prod` ke akun Vercel nyata belum dijalankan pada sesi ini.

## Keterbatasan dan handoff

- Deploy ke Vercel cocok untuk seluruh endpoint REST stateless; jika nanti mengaktifkan WebSocket & LiveKit, jalankan `cmd/api/main.go` di host stateful (Railway/Render/Fly.io/VPS) dengan LiveKit Cloud.
- Pastikan env `GOOGLE_REDIRECT_URL` di Vercel & Google Cloud Console disesuaikan ke domain Vercel saat deploy.
