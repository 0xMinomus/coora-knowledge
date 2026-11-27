# Freeze Final Semifinal (`FE 36b8d8a` & `BE 99eba62`): Branding, Landing Page, & Read Receipts

- Waktu UTC: 2026-11-27T06:40:00Z
- Area: pm
- Status: kode frontend & backend dinyatakan final untuk Semifinal STACK 2026 (`https://coora.tech` & `https://20-205-4-142.sslip.io` live)
- Branch: memory/pm/semifinal-freeze-20261127
- Referensi kode: coora-frontend@36b8d8a, coora-backend@99eba62
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Rencana dan Validasi]] · [[Coora - Status Repository]]

## Konteks dan perubahan

PM (Andika) menyatakan repository **frontend** dan **backend** telah masuk status **final untuk Semifinal STACK 2026** per **27 November 2026**.

1. **Frontend Final Semifinal (`coora-frontend` @ `36b8d8a`, +10 commit sejak `75cc4be`):**
   - **Branding, Logo & OG Share (`bdfad63`, `36b8d8a`):** Logo semut resmi Coora (`lib/shared/coora_mark.dart`, `web/icons/coora-mark.svg`, `web/favicon.svg`, `apple-touch-icon.png`) menggantikan placeholder `"c"`, ditambah `web/og-image.png` dan tag Open Graph/share preview.
   - **Landing Page & Login (`15ff5ac`, `b27f2a9`, `0dae652`, `221c1a9`):** Halaman landing tamu lengkap (`landing_page.dart`, `landing_motion.dart`, showcase WebP EN/ID mode terang/gelap) dan isolasi `COOP: same-origin` + `COEP: credentialless` khusus tamu (`missing cookie: coora_auth` di `web/vercel.json`) agar pengguna login tetap bebas `COOP`/`COEP` untuk iframe Google Docs/Sheets/Slides.
   - **Fitur & Polish (`70624ef`, `6754c96`, `3e407a9`, `cf9a9a8`):** Alur wajib `/complete-profile` hingga akun baru memilih `@username`, centang ganda *read receipts* chat (`receipt.updated`), menu keluar workspace (*Leave Workspace*) di sidebar, serta slider volume & auto-sync YouTube Music Jam.
   - **Suite uji:** meningkat menjadi **95 test** (`85 test()` + `10 testWidgets()` di 9 file).

2. **Backend Final Semifinal (`coora-backend` @ `99eba62`, +2 commit sejak `4ee4e13`):**
   - **Username Onboarding (`adbc15c`):** Akun pendaftar baru mulai dengan `username` kosong agar alur `/complete-profile` berjalan konsisten dan mengunci `username_changed_at` saat konfirmasi awal.
   - **Chat Read Receipts (`99eba62`):** Migrasi **`000009_chat_reads`** (total **24 tabel** PostgreSQL dengan RLS), endpoint `POST .../messages/read` monotonik & `GET .../messages/reads`, event WS `receipt.updated` (di luar prefix `chat.*`), `api/openapi.yaml` naik ke **`v0.4.1` (62 paths)**, `go test -race` lulus di seluruh 12 package, dan `TestLiveSupabaseSmoke` lulus (`7.71s`).
   - **Catatan audit PM:** Commit `99eba62` menyunting 2 baris di `coora-backend/AGENTS.md` untuk mencatat migrasi `000009` & `chat_reads`; dicatat terbuka demi kepatuhan protokol vault.

3. **Public Usability Testing (Sedang Berjalan, 27 Nov 2026):**
   - Google Form evaluasi (`17` pertanyaan, 4 halaman: `https://bit.ly/cooratech`) sudah dipublikasikan dan ditautkan ke sheet respons mentah privat (`1KGrFsPLslwPeyJTvj2dDkOGLBm7e9swYUCA73rZDNFM`) tanpa mencampur PII (screenshot Q14, Gmail Q16, WA Q17) ke sheet publik juri.

## Verifikasi

- `git pull --ff-only origin main` bersih pada ketiga repo: `coora-frontend` → **`36b8d8a`**, `coora-backend` → **`99eba62`**, `coora-knowledge` → `2a6a485` (sebelum commit ini).
- Probe live `https://www.coora.tech/` (`last-modified: Fri, 27 Nov 2026 05:50:02 GMT` = `13:50 WITA`):
  - Tanpa cookie `coora_auth` (tamu): `HTTP/2 200` + `COOP: same-origin` & `COEP: credentialless`.
  - Dengan `Cookie: coora_auth=1` (pengguna login): `COOP`/`COEP` tidak dikirim (aman untuk iframe Google Docs/Sheets/Slides).
  - Aset branding `/og-image.png` & `/icons/coora-mark.svg` aktif (`200`).
- Probe live Azure VM (`https://20-205-4-142.sslip.io`): `/api/v1/health` `200 db: ok`, `/api/v1/auth/login` `403`, `/api/v1/auth/username/check` `401`, serta endpoint baru `GET .../messages/reads` & `POST .../messages/read` terkonfirmasi aktif (`401`).
- Validasi vault `python3 tools/check_vault.py` lulus.

## Keterbatasan dan handoff

- **Belum disinkronkan ke `Coora_Proposal`:** Commit SHA final (`36b8d8a` / `99eba62` / SHA vault ini), migrasi `000001`–`000009` (24 tabel), `95` test Flutter, dan fitur landing/logo/read receipts sebaiknya disinkronkan sekaligus bersama hasil **Public Usability Testing** (`n >= 5–15`) & skor Lighthouse Mobile pasca-landing agar tidak perlu revisi berulang.
- **Sisa menuju deadline 30 Nov 2026 23:59 WIB:** Rekap Public Testing anonim ke `Public_Testing_Summary`, update final `Coora_Proposal` (§5.2, §5.5, §6.1, screenshot + diagram, tetap ≤ 10 halaman isi), ganti Appendix dengan *Declaration of Originality* bertanda tangan 4 anggota, dan rekam video ≤ 2 menit (≥ 1080p, English).
