# Handoff fix COEP Google Docs iframe dan diagnosis token LiveKit

- Waktu UTC: 2026-11-24T08:46:47.310558+00:00
- Area: backend
- Status: handoff merged ke `coora-backend` `main`; fix header `web/vercel.json` dan pengisian `LIVEKIT_API_SECRET` live menunggu eksekusi FE & VM
- Branch: memory/backend/handoff-google-coep-voice-20261124
- Referensi kode: `0xMinomus/coora-backend` PR #15 (`https://github.com/0xMinomus/coora-backend/pull/15`, commit `db031cd`); `0xMinomus/coora-frontend` `main` (`add154d`, `web/vercel.json` & `lib/features/files/files_page.dart`)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261124T071926035187Z-f06659b7192a41c0b548a874043e96c9-aktifkan-cors-vercel-coora-workspace-dan-auth-testing-sement]]

## Konteks dan perubahan

1. **Pembaruan Handoff Frontend (`coora-backend/HANDOFF.md` §4.1 via PR #15)**:
   - Diinvestigasi error saat membuka Google Docs di `iframe` pada `https://coora-workspace.vercel.app`:
     - **Firefox**: `NS_ERROR_DOM_COEP_FAILED`.
     - **Chromium**: `refused to connect` di dalam `iframe`.
   - Akar masalah berada pada `web/vercel.json` di `coora-frontend` baris 30–31 yang memasang `Cross-Origin-Opener-Policy: same-origin` dan `Cross-Origin-Embedder-Policy: credentialless`.
   - `COEP: credentialless` memblokir embed lintas-origin Google Docs di Firefox dan memaksa `iframe` di Chromium memuat tanpa cookie sesi Google, sehingga permintaan yang dialihkan ke `accounts.google.com` ditolak oleh `X-Frame-Options: DENY` (`refused to connect`).
   - Diperbarui instruksi di `HANDOFF.md` agar `coora-frontend` menghapus `COEP: credentialless` (atau mengubah ke `unsafe-none`) serta menghapus/mengubah `COOP: same-origin` pada `web/vercel.json`, lalu me-redeploy Vercel (`skwasm` tetap berjalan lewat fallback single-threaded Wasm saat `crossOriginIsolated=false`).
2. **Diagnosis Error Voice Call (`invalid token`)**:
   - Pemeriksaan JWT `access_token` dari log konsol browser saat mencoba terhubung ke `wss://coora-backend-umbhr137.livekit.cloud/rtc/v1` membuktikan tanda tangan HS256 token tersebut cocok byte-per-byte dengan key `••••••••••••••••••••••••••••••••` (32 karakter sensor U+2022), sementara klaim payload (`iss: APIURVXbsdsm4WU`, `sub`, `video` grants, `nbf`, `exp`) sudah sesuai.
   - Artinya `LIVEKIT_API_SECRET` di `C:\coora\.env` pada VM Azure masih berisi teks sensor (atau task `CooraAPI` belum di-restart setelah pembaruan `.env`).

## Verifikasi

- `python3` dekode & cek HMAC-SHA256 JWT LiveKit dari log konsol Firefox (`iss: APIURVXbsdsm4WU`, `nbf: 2026-11-24 08:34:47+00:00`, `exp: 2026-11-24 10:34:47+00:00`) → `matches 32 bullets: True`.
- Pembacaan `coora-frontend/web/vercel.json` baris 25–32 dan `coora-frontend/lib/features/files/files_page.dart` baris 250–440 mengonfirmasi header `COOP: same-origin` / `COEP: credentialless` serta mekanisme fallback tombol `Buka di Google` (`web_view_url`) dan `Baca saja` (`preview_url`).
- `gh pr merge 15 --repo 0xMinomus/coora-backend --squash --delete-branch --match-head-commit 24c9e3489c77fbaf0b84989485b61028be87c7a9` dan `git pull --ff-only origin main` → PR #15 berstatus merged ke `0xMinomus/coora-backend` `main` pada `db031cd`.
- Belum mengedit langsung `coora-frontend/web/vercel.json` maupun `C:\coora\.env` di VM Azure; tes end-to-end ulang Voice Room dan iframe Docs setelah kedua pihak memperbarui konfigurasi belum dilakukan.

## Keterbatasan dan handoff

- **Frontend (`coora-frontend`)**: hapus header `COEP: credentialless` dan `COOP: same-origin` di `web/vercel.json` lalu redeploy `https://coora-workspace.vercel.app`; tetap sediakan fallback `Buka di Google` / `preview_url` untuk file `shared_anyone: false` atau browser yang memblokir third-party cookie.
- **Operator Backend VM (`C:\coora\.env`)**: isi `LIVEKIT_API_SECRET` dengan secret asli dari LiveKit Cloud (tanpa karakter sensor `•`), lalu restart `CooraAPI`.
- **Google OAuth user testing**: error pada layar rekan pengguna masih menunggu tangkapan layar/pesan error persis untuk dibedah setelah verifikasi dasar di mesin utama.
