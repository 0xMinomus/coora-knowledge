# Update v0.4.1 username & typing, hapus Forms/Keep dari Semifinal, dan revisi Task 2 Final Day

- Waktu UTC: 2026-11-26T15:21:00Z
- Area: pm
- Status: terverifikasi pada produksi live (`https://www.coora.tech` & `https://20-205-4-142.sslip.io`) + keputusan scope PM
- Branch: memory/pm/v041-20261126
- Referensi kode: coora-frontend@75cc4be, coora-backend@4ee4e13
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Rencana dan Validasi]] · [[Coora - Status Repository]]

## Konteks dan perubahan

1. **Frontend (`coora-frontend` @ `75cc4be`, +8 commit sejak `93fb597`):**
   - Memperbaiki animasi soundwave rekaman voice note (`_recordLevels` growable & rebuild analyser), menambahkan indikator live `typing.update` / `typing.updated` (`typing|recording|idle`), prioritas `@username` mention & hover, hardening izin Web Push user-gesture + fallback OS (`web/sw.js`), serta pembaruan tema navy dark mode & kontras warna AA (`75cc4be`).
   - **Google Forms & Google Keep/Notes disembunyikan dulu dari Semifinal** (`kShowFormsAndNotes = false` di `file_widgets.dart`) agar fokus produk Semifinal bersih pada Google Docs, Sheets, dan Slides.
   - Suite uji di repo meningkat menjadi **93 test** (`83 test()` + `10 testWidgets()` di 9 file).
   - **Arah kerja frontend selanjutnya:** fitur inti sudah cukup untuk Semifinal; fokus berikutnya memperkuat **branding, logo, dan landing page** `https://coora.tech`.

2. **Backend (`coora-backend` @ `4ee4e13`):**
   - Menambahkan migrasi **`000008_user_username`** (`users.username` unik + `username_changed_at`), endpoint `GET /api/v1/auth/username/check`, persistensi `username` di `PATCH /auth/me` (`409 username_taken`), `Member.username` pada `/members`, `sender_username` pada chat, serta relay WebSocket `typing.update` -> `typing.updated` dengan rate limit.
   - **Arah kerja backend selanjutnya:** menyisakan **1 tugas akhir verifikasi/penyempurnaan agar `username` benar-benar berfungsi mulus end-to-end** bersama frontend pada skenario 2 akun.

3. **Keputusan PM — Perubahan Final Day Task 2 (menggantikan *Course Project Templates*):**
   - **Task 1 (tetap):** AI Meeting Summary & Kanban Suggestions (consent, kuota harian Gemini, cleanup buffer, review/edit wajib).
   - **Task 2 (BARU — Expanded Workspace Files & Native Tools):** Menggantikan *Course Project Templates* karena manfaat harian yang jauh lebih luas bagi mahasiswa. Cakupan: memperluas konektor file eksternal (**Google Forms, Google Keep, Google Colab**, dsb.) sekaligus menambahkan **alat workspace bawaan tanpa akun Google**, seperti **plain notepad** dan **blank drawing canvas / whiteboard** di dalam tab Coora.
   - **Task 3 (tetap):** Voice Room Camera & Screen Sharing (`FR-20`, `FR-21`, kamera off saat join, tanpa rekaman video/AI capture).

4. **Sinkronisasi Proposal & QA Sheet:**
   - `Coora_Proposal` diperbarui untuk SHA terbaru, migrasi `000001`–`000008`, `93` test Flutter, penghapusan klaim Forms/Keep aktif di Semifinal, serta Task 2 Final Day baru (`Expanded Workspace Files & Native Tools`).
   - `Coora_QA_and_Public_Testing_2026` diselaraskan (SHA `75cc4be` / `4ee4e13` dan `QA-06` difokuskan ke Docs/Sheets/Slides).

## Verifikasi

- `git pull --ff-only origin main` bersih pada ketiganya: `coora-frontend` → `75cc4be`, `coora-backend` → `4ee4e13`, `coora-knowledge` → `0de71da` (sebelum commit ini).
- Probe live `https://www.coora.tech/`: `HTTP/2 200`, `last-modified: Thu, 26 Nov 2026 15:14:52 GMT` (`23:14 WITA`).
- Probe live `https://20-205-4-142.sslip.io/api/v1/health` → `200 db: ok`; `GET /api/v1/auth/username/check?username=testuser` → `HTTP/2 401` (mengonfirmasi rute `4ee4e13` aktif di VM).
- Catatan toolchain lokal: `flutter test` (`93` test di 9 file) dan `go test -race` (`12` paket) dilaporkan lulus di memori/CI repo; tidak dijalankan ulang di Linux lokal (tanpa Flutter SDK, Go lokal `1.26.10` < `1.27`).

## Keterbatasan dan handoff

- **Frontend (Anggra):** Fokus branding, logo, landing page `coora.tech`, dan re-run Lighthouse Mobile pasca-update.
- **Backend (Art):** Selesaikan 1 tugas akhir verifikasi/fix agar `username` (edit, `@username` mention, sync antar-member) berjalan penuh end-to-end.
- **QA & Submission (Abi + Andika, 27–30 Nov):** Uji `QA-01..QA-10` (termasuk `@username` & `typing.updated`), Public Usability Testing + Google Form (`27 Nov`), video demo ≤ 2 menit, dan Declaration of Originality bertanda tangan sebelum **30 Nov 2026 23:59 WIB**.
