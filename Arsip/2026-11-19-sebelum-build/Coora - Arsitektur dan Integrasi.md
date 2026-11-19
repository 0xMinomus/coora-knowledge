# Coora — Arsitektur dan Integrasi

Induk: [[PRD]] · Terkait: [[Coora - Kebutuhan Produk]] · [[Coora - Rencana dan Validasi]] · [[Coora - Limitasi dan Risiko]]

## Pembaruan build — 19 November 2026

Pengguna melaporkan lolos Semifinal. Keputusan repository: **frontend dan backend terpisah, satu repo vault bersama**. Stack tetap Flutter/Dart, Go dan Supabase PostgreSQL sesuai abstrak terakhir. Rekomendasi clone berdampingan, instruksi AI per repo, kontrak API, environment dan akses ada di [[Coora - Environment Build dan Kolaborasi]]. Belum ada repo atau layanan yang disiapkan pada sesi saran ini; auth, versi toolchain, transport voice/realtime dan hosting masih perlu dikunci dengan implementasi teruji tim. Keberhasilan eksperimen sebelumnya tidak otomatis membuktikan seluruh produk sudah terintegrasi.

## Rancangan teknologi

| Lapisan | Rencana | Status |
| --- | --- | --- |
| Frontend terkini | Flutter, Dart | Sesuai perubahan abstrak live pengguna 10 November 2026; React/TypeScript/Vite adalah arah sebelumnya. Uji editor/voice tidak otomatis membuktikan seluruh frontend selesai. |
| Backend | Go | Backend API & middleware Gemini |
| Database | Supabase PostgreSQL melalui backend tradisional | Penyimpanan data workspace, tugas, teks ringkasan |
| Voice room & Real-time | Voice room mandiri & sinkronisasi real-time | **Telah diuji & berhasil** oleh tim (8–9 Nov 2026) |
| Integrasi Google Workspace | Embedding editor Docs, Sheets, Slides di web | **Telah diuji & berhasil** oleh tim (8–9 Nov 2026) |
| Hosting | Vercel (frontend) + server backend Go/realtime | Opsi deployment |
| Mobile dan desktop | Akan dikembangkan setelah fokus awal web | Ditunda pasca-web |

Infrastruktur komunikasi suara mandiri dan penyematan dokumen Google Workspace telah berhasil diuji oleh tim pada 8–9 November 2026. Fokus teknis berikutnya adalah menghubungkan luaran audio voice room ke Gemini API dengan penegakan limit harian dan peninjauan usulan tugas.

## Google Workspace

**Tujuan pengguna:** Google Docs, Sheets, dan Slides tampil dan dapat diedit di Coora tanpa membuka tab baru, dengan perubahan tercermin pada file Google dan kolaborasi sesuai izin yang berlaku.

**Status pengujian (Tervalidasi 8–9 Nov 2026):**
Tim telah melakukan pengujian teknis langsung dan berhasil menyematkan editor interaktif Google Docs, Sheets, dan Slides di dalam antarmuka web Coora tanpa harus memaksa pengguna berpindah tab. Pengguna menghubungkan akun Google mereka via OAuth (menggunakan Google Drive scopes serta Docs, Sheets, dan Slides APIs) untuk memberikan izin akses file terkait.

Rujukan: [Google Docs API](https://developers.google.com/workspace/docs/api/concepts/request-response), [Google Sheets API](https://developers.google.com/workspace/sheets/api/guides/values), [Google Slides API](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/batchUpdate), [Google Drive authorization scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth).

## AI, audio, biaya, dan privasi

### A. Pengelolaan API Key & Batas Harian (Disetujui 9 Nov 2026)
- AI bersifat opsional (*on-demand* via tombol di voice room) untuk merangkum diskusi dan menyarankan tugas baru.
- Tim Coora menyediakan dan mengelola Gemini API key secara aman di backend serta menanggung biaya pemakaiannya. Pengguna tidak pernah diminta memasukkan API key pribadi.
- **Konfigurasi Limit Harian:**
  - Kuota harian workspace: Maksimal 5 sesi ringkasan suara AI (atau akumulasi durasi audio ~60 menit) per workspace per hari.
  - Kuota pemicuan individu (anti-spam): Maksimal 3 kali aktivasi per anggota per hari.
  - Penanganan saat limit tercapai: Tombol AI dinonaktifkan sementara disertai pesan informatif bahwa kuota harian tercapai (reset pukul 00.00 WIB). Kanban, chat, voice room, dan Google Workspace tetap berfungsi penuh secara manual.

### B. Kebijakan Privasi & Siklus Hidup Audio (Ditetapkan 9 Nov 2026)
1. **Zero Permanent Storage (Ephemeral Processing):** Coora **tidak pernah** menyimpan rekaman audio secara permanen di storage server maupun Supabase. Audio hanya ditampung sementara dalam *in-memory buffer* backend selama sesi AI berlangsung. Begitu audio dikirim ke Gemini API dan hasil teks (ringkasan & usulan tugas) diterima, buffer audio **langsung dihapus seketika (*instant purge*)**. Hanya teks ringkasan dan tugas yang telah disetujui anggota yang disimpan ke database.
2. **Transparansi & Persetujuan Live (Visual & Audio Indicator):**
   - Saat tombol AI diaktifkan, banner visual mencolok muncul di antarmuka seluruh peserta voice room: `● AI Assistant Active: Summarizing discussion & extracting tasks`.
   - Notifikasi suara singkat (*audio chime*) berbunyi di awal sesi.
   - Setiap peserta bebas melakukan *mute* atau meminta sesi AI dihentikan jika rapat membahas hal sensitif.
3. **Kepatuhan Privasi Data & Data Sintetis untuk Lomba:**
   - Prompt sistem backend diinstruksikan untuk tidak mengekstrak atau menyimpan informasi identitas pribadi (PII).
   - Seluruh pengujian, materi video demo Semifinal, dan live demo Final Day STACK 2026 wajib menggunakan **data sintetis** (skenario proyek fiktif mahasiswa) agar mematuhi Gemini API Terms dan integritas lomba.

Rujukan: [Gemini Audio Understanding](https://ai.google.dev/gemini-api/docs/audio), [Gemini API key](https://ai.google.dev/gemini-api/docs/api-key), [Gemini API Terms](https://ai.google.dev/gemini-api/terms).
