# Handoff keep-alive DOM iframe 1-tab untuk coora.tech

- Waktu UTC: 2026-11-24T10:15:56.774027+00:00
- Area: backend
- Status: merged ke `coora-backend` `main`; menantikan perbaikan `files_page.dart` dan `router.dart` di `coora-frontend`
- Branch: memory/backend/handoff-keepalive-1tab-20261124
- Referensi kode: `0xMinomus/coora-backend` PR #18 (`https://github.com/0xMinomus/coora-backend/pull/18`, commit `1dc9a1b`); `0xMinomus/coora-frontend` `lib/features/files/files_page.dart` & `lib/app/router.dart`
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261124T094611136880Z-4ed8146fb11a4659b497e35bd3463afb-kembalikan-izin-drive-type-anyone-agar-iframe-tetap-terbuka]]

## Konteks dan perubahan

Menyelaraskan `coora-backend/HANDOFF.md` dengan kondisi produksi aktif (`https://www.coora.tech/` dan `ALLOW_PASSWORD_AUTH=false` Google-only) serta menegaskan prinsip inti Coora sebagai aplikasi **1 tab** (`embed_url` `/edit` langsung di dalam iframe tanpa memaksa pengguna membuka tab baru atau mengubah pengaturan browser secara manual):

1. Header `Cross-Origin-Embedder-Policy: credentialless` dan `Cross-Origin-Opener-Policy: same-origin` telah dikonfirmasi sudah dihapus pada deploy live `https://www.coora.tech/`.
2. Teridentifikasi akar bug berlipatnya pengunjung "Anonim" saat berpindah file atau menu workspace: `files_page.dart` hanya me-render 1 `_Embed` aktif dengan `ValueKey('${f.id}-$_preview')` dan `ShellRoute` di `router.dart` me-dispose `FilesPage` saat berpindah tab, sehingga `<iframe>` terus dihancurkan dan dibuat ulang dari nol.
3. Handoff FE (`HANDOFF.md` §4.1) kini meminta `coora-frontend` mempertahankan DOM `<iframe>` yang sudah dibuka memakai `IndexedStack` / `Offstage` di `files_page.dart` (dan menjaga state `FilesPage` di `router.dart` bila memungkinkan).

## Verifikasi

- `curl -sI https://www.coora.tech/` → HTTP/2 `200`, tanpa header `Cross-Origin-Embedder-Policy` maupun `Cross-Origin-Opener-Policy`.
- Pemeriksaan `coora-frontend/lib/features/files/files_page.dart` baris 351–359 dan `coora-frontend/lib/app/router.dart` baris 55–115.
- `gh pr merge 18 --repo 0xMinomus/coora-backend --squash --delete-branch --match-head-commit 7b618f46d08c9d842805c2ee249ac2b016fc8736` → **Merged ke `0xMinomus/coora-backend` `main` (`1dc9a1b`)**.

## Keterbatasan dan handoff

- **Frontend (`coora-frontend`)**: menunggu implementasi `IndexedStack` / `Offstage` di `files_page.dart` (dan keep-alive route `file` di `router.dart`) lalu redeploy ke `https://www.coora.tech/`.
- **Catatan perilaku browser**: bila browser pengguna memblokir third-party cookie `docs.google.com` di iframe secara bawaan, tombol `Sign in`/`Login` dapat tetap terlihat, tetapi keep-alive DOM memastikan user tetap dapat langsung mengedit dalam 1 tab tanpa memicu "Anonim" berlipat ganda.
