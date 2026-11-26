# Hardening Web Push anti SSRF DNS rebinding ownership hijack kuota dan UUID notifikasi

- Waktu UTC: 2026-11-26T04:26:17.738507+00:00
- Area: backend
- Status: selesai; pushed ke `0xMinomus/coora-backend` `main` (`5e6a8d8`)
- Branch: memory/backend/webpush-ssrf-sec-20261126
- Referensi kode: `0xMinomus/coora-backend@5e6a8d8` (`internal/webpush/webpush.go`, `internal/notification/*`, `ENDPOINT.md`, `HANDOFF.md`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261126T022010425965Z-335c00be661c4e249d3fad91b345194d-perbaikan-terpadu-backend-chat-attachment-google-forms-notes]]

## Konteks dan perubahan

Menindaklanjuti 3 temuan audit keamanan baru pasca-`455f7d6` terkait Web Push dan validasi notifikasi:

1. **[HIGH] Anti-SSRF & Anti-DNS Rebinding Web Push (`internal/webpush/webpush.go`, `internal/notification/handler.go`)**:
   - Menambahkan `webpush.ValidateEndpoint(raw)` (wajib skema `https://`, menolak kredensial URL, `localhost`/`*.localhost`/`*.local`/`*.internal`/single-label host, serta menolak seluruh IP loopback, privat RFC1918/RFC4193, link-local termasuk `169.254.169.254` IMDS & `fe80::/10`, CGNAT `100.64.0.0/10`, multicast, dan unspecified — termasuk IPv4-mapped IPv6).
   - Menambahkan `webpush.ValidateSubscriptionKeys(p256dh, auth)` pada `POST /api/v1/notifications/push/subscribe`.
   - `webpush.NewClient` memasang `http.Transport` dengan `Proxy: nil`, custom `DialContext` yang me-resolve IP dulu (`LookupNetIP`), memverifikasi seluruh alamat hasil resolusi adalah IP publik via `isPublicPushAddr`, dan mendial IP terverifikasi secara langsung (anti-DNS rebinding), serta `CheckRedirect` menolak pengalihan HTTP (`http.ErrUseLastResponse`).

2. **[MEDIUM] Anti-Ownership Hijack & Kuota `push_subscriptions` (`internal/notification/repository.go`, `model.go`, `handler.go`)**:
   - `GormRepository.UpsertPushSubscription` dibungkus transaksi + row locking (`FOR UPDATE`) pada `endpoint`: menolak **`409 push_endpoint_conflict`** jika `endpoint` sudah terdaftar atas `user_id` lain (tidak lagi menimpa `user_id`), serta membatasi maksimal **`20`** subscription per pengguna (`MaxPushSubscriptionsPerUser`, membalas **`409 push_quota_exceeded`** jika terlampaui).

3. **[LOW] Validasi UUID `GET /notifications?workspace_id=` & Catatan Transisi `?token=`**:
   - `GET /api/v1/notifications` kini memanggil `httputil.RequireUUID` ketika query `workspace_id` tidak kosong (`400 validation_error`).
   - Fallback query `?token=` pada WebSocket (`handleWS`) dan media (`RequireAuthAllowQuery`) **tetap dipertahankan sementara** sampai `coora-frontend` selesai bermigrasi ke `POST /api/v1/auth/ws-ticket` (`?ticket=`) sesuai catatan di `HANDOFF.md` agar sesi frontend produksi tidak langsung terputus.

## Verifikasi

- `gofmt -s -w .`, `go vet ./...`, dan `go test -race -count=1 ./...` di `coora-backend`: lulus seluruh 12 package uji (`webpush` termasuk `TestPushEndpointSSRFRejected`, `notification` termasuk `TestPushSubscribeSecuritySSRFConflictQuotaAndListUUID`).
- Rebuild `bin/coora-api.exe` (`16M`) selesai di atas perubahan kode `5e6a8d8`.
- Validasi vault dijalankan via `python3 tools/check_vault.py` sebelum push.

## Keterbatasan dan handoff

- Copy ulang `bin/coora-api.exe` terbaru ke Azure VM dan restart `CooraAPI`.
- Setelah `coora-frontend` resmi memindahkan WebSocket & streaming lampiran/voice note ke `?ticket=` (`POST /api/v1/auth/ws-ticket`), jadwalkan penghapusan fallback `?token=` di backend (`handleWS` dan `RequireAuthAllowQuery`).
