# Migrasi deployment Vercel frontend ke akun andika9 project coora

- Waktu UTC: 2026-12-25T13:51:25.164657+00:00
- Area: frontend
- Status: selesai; live di https://www.coora.tech (project Vercel `andika9/coora`)
- Branch: memory/frontend/vercel-migration-20261225
- Referensi kode: coora-frontend@fa3b2b1
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Pemindahan hosting Vercel frontend dari akun/team teman (`AetherFex`, project `coora-workspace`) ke akun Vercel Andika (`0xminomus`, team `andika9`) karena domain `coora.tech` dipegang Andika.

1. **Build dan deploy project baru (`andika9/coora`):**
   - Pull `coora-frontend` `main` ke commit `fa3b2b1`.
   - Build produksi dengan `flutter build web --release --wasm --no-web-resources-cdn --tree-shake-icons` (tanpa `COORA_DEMO=true`; `apiBase` default `https://api.coora.tech`).
   - Buat project `coora` (`prj_TcULchAs0nXdJWggR4sRnGCXu6Nx`) di team `andika9` dan deploy salinan bersih `build/web` dari luar repo via `vercel --prod --yes` (`https://coora-seven.vercel.app`).
2. **Pemindahan domain dan zona DNS `coora.tech`:**
   - Domain `www.coora.tech` dan `coora.tech` dilepas dari `AetherFex/coora-workspace` (`Disconnect Domain`) dan dihapus dari daftar domain akun lama.
   - Domain dihubungkan ke `andika9/coora`: `www.coora.tech` sebagai domain produksi utama dan `coora.tech` sebagai redirect `308` ke `www.coora.tech`.
   - Nameserver domain `coora.tech` di registrar diarahkan ke `ns1.vercel-dns.com` dan `ns2.vercel-dns.com`, lalu **Vercel DNS** diaktifkan pada `andika9/coora.tech`.
   - Record backend `api` (`A` -> `20.205.4.142`, TTL 60, `rec_5566a751eea61e70274430d6`) ditambahkan via `vercel dns add coora.tech api A 20.205.4.142` bersama record `ALIAS` dan `CAA` bawaan Vercel.
3. **Dampak backend:**
   - Tidak ada perubahan kode frontend maupun konfigurasi backend (`https://api.coora.tech` di Azure VM), karena origin frontend tetap `https://www.coora.tech` dan `https://coora.tech`.

## Verifikasi

- `curl -sI https://coora.tech/` mengembalikan `HTTP/2 308` -> `https://www.coora.tech/`.
- `curl -sI https://www.coora.tech/` mengembalikan `HTTP/2 200` dengan header `web/vercel.json` (`Cross-Origin-Opener-Policy`, `Cross-Origin-Embedder-Policy`, `Content-Security-Policy`, `Permissions-Policy`).
- `curl -s -i -H "Origin: https://www.coora.tech" https://api.coora.tech/api/v1/home` mengembalikan `HTTP/2 401` (`unauthenticated`) dengan header `access-control-allow-origin: https://www.coora.tech`.
- `vercel dns ls coora.tech` menampilkan record `api A 20.205.4.142`.
- `vercel domains inspect coora.tech` menunjukkan project `coora` terhubung dan `Intended Nameservers: ns1.vercel-dns.com, ns2.vercel-dns.com` (`Current Nameservers` masih menampilkan `ns1.dns.host`–`ns4.dns.host` selama sisa propagasi cache; kedua zona memuat record yang sama selama transisi).

## Keterbatasan dan handoff

- Deploy produksi masih manual lewat CLI dari salinan bersih `build/web` di luar repo (belum ada workflow GitHub Actions auto-deploy ke Vercel).
- Command deploy ulang dari `coora-frontend/`:
  `flutter build web --release --wasm --no-web-resources-cdn --tree-shake-icons` lalu salin `build/web` ke folder sementara di luar repo dan jalankan `vercel link --project coora --yes && vercel --prod --yes`.
