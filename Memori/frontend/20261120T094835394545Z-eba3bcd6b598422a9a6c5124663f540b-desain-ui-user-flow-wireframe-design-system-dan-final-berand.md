# Desain UI user flow wireframe design system dan final beranda

- Waktu UTC: 2026-11-20T09:48:35.394545+00:00
- Area: frontend
- Status: desain v1 oleh Anggra (UI/UX) untuk direvisi; belum diimplementasikan di Flutter dan belum diuji pengguna. Login Google bertabrakan dengan auth backend saat ini (lihat bagian konflik)
- Branch: memory/frontend/ui-desain-20261120
- Referensi kode: Belum ada kode FE; desain di file FigCraft lokal Anggra
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Survei Mahasiswa]]

## Konteks dan perubahan

Sesi UI/UX 20 November 2026 atas arahan Anggra, dibantu Claude (AI) di Claude Code
untuk analisis, penyusunan flow, wireframe, design system dan layar final di FigCraft.
Material bantuan AI ini perlu masuk deklarasi kompetisi.

File desain: `coora-workspace/Coora - User Flow dan Wireframe Beranda.figcraft`
di laptop Anggra, **tidak** di-commit ke repo mana pun. Empat page:

### 01 · User Flow

Fokus onboarding sampai beranda. Dua jalur:
- **A · Daftar sendiri (koordinator):** buka Coora → masuk → cek sudah punya workspace →
  beranda baru daftar (checklist 4 langkah) → buat workspace → undang anggota (link ke
  WhatsApp) → hubungkan Google (boleh "nanti") → tugas pertama → beranda sudah berjalan.
- **B · Dari undangan (anggota, sering di HP):** link WhatsApp → cek undangan berlaku
  (tidak: layar error + minta link baru) → halaman undangan → masuk bila belum, konteks
  undangan disimpan → jadi anggota (tanpa duplikasi) → beranda dari undangan →
  hubungkan Google (nanti: file tampil "butuh akses", chat/tugas tetap jalan) → workspace.

Keputusan IA: **beranda lintas workspace** menjadi layar pertama setelah masuk, berisi
Tugasmu (urut deadline), Jadwal terdekat (termasuk voice aktif) dan Butuh perhatian.
Urutan isi mengikuti metrik validasi abstrak: pemilik, deadline dan follow-up terlihat
tanpa klik. Tugas terlambat ditampilkan sebagai jumlah tanpa nama orang, sesuai larangan
label "anggota malas" di catatan PM.

### 02 · Wireframe

Grayscale, data sintetis, tiap layar punya catatan interaksi (state, error, loading):
W-01 Masuk/Daftar · W-02 Beranda baru daftar · W-03 Modal buat workspace ·
W-04 Modal undang anggota · W-05 Halaman undangan (HP 390) · W-06 Undangan tidak
berlaku (HP) · W-07 Beranda dari undangan · W-08 Beranda sudah berjalan.
Template proyek (Final 2) sengaja tidak muncul di onboarding semifinal.

### 03 · Design System

- **Palet (diputuskan Anggra 20 Nov):** hitam-putih dominan, aksen **hijau telur asin**.
  Tidak ada kode baku untuk warna itu; `telur-asin/300 = #A9E3D5` adalah tafsiran.
  Tombol utama berisi telur asin dengan label hitam (12:1). Nav aktif `telur-asin/100`.
  Status sukses/selesai/voice aktif ikut ramp hijau yang sama (`telur-asin/700` di atas
  `/50`, 5,4:1). Merah dan kuning hanya untuk terlambat/error dan dekat deadline/hambatan.
- **Variabel dua lapis:** Primitif (14 abu hangat, 10 telur asin, status) → Token
  semantik (`bg/*`, `border/*`, `text/*`, `action/*`, `accent/*`, `status/*`).
  Kontras dihitung: teks utama 17:1, sekunder 6,5:1, `border/strong` 3,1:1,
  placeholder 4,3:1 (khusus placeholder).
- **Tipografi:** Instrument Sans (Google Fonts), 10 text style dari Display 40 sampai
  Keterangan 13; tidak ada teks di bawah 13 px. Spacing kelipatan 4, radius 8/12/20/full,
  dua bayangan (melayang, modal).
- **Komponen (main component + varian):** Tombol (Utama/Sekunder/Tautan × Default,
  Hover, Ditekan, Fokus, Memuat), Field (termasuk error), Kolom cari Ctrl K, Tab pil,
  Badge, Status tugas, Avatar, Item nav, Item workspace, Voice bar, Langkah checklist,
  Baris tugas, Kartu tugas (normal/hambatan/selesai), Kartu statistik, Kartu workspace
  (ringkas dengan persentase), Item chat, Pesan chat, Banner, Modal, Layar kosong,
  15 ikon penanda (implementasi disarankan memakai Lucide).
- Panduan: skill design-taste-frontend (satu sistem, kontras, sentence case) dan pola
  dari "Team workspace dashboard UI kit" (Alex Morethan, Behance): panel di atas kanvas,
  sidebar bergrup, tab pil, daftar chat. Hanya polanya; visual, aset dan warna tidak dipakai.
- Ekspor token ke Dart **ditahan** sampai warna dinyatakan final oleh Anggra.

### 04 · Final Design (1440 × 900, dirakit dari instance komponen)

- **F-01 Masuk:** satu tombol "Lanjutkan dengan Google" (gaya putih bergaris sesuai
  aturan tombol Google), catatan akun dibuat otomatis; panel kanan telur asin berisi
  pratinjau komponen asli.
- **F-02 Beranda baru daftar:** checklist 4 langkah (1 aktif, 3 terkunci), kartu
  "Diundang ke kelompok?" dengan field link, pratinjau isi beranda.
- **F-03 Beranda sudah berjalan:** Tugasmu lintas 3 workspace (terlambat/besok/netral),
  Workspace-mu dengan kartu ringkas + persentase (revisi Anggra), Jadwal terdekat
  (voice aktif + Gabung), Butuh perhatian.
- Tanggal contoh disesuaikan dengan kalender: 20 Nov 2026 jatuh pada Jumat.

## Konflik dan keputusan terbuka

1. **Login Google vs auth backend.** Desain memakai login Google saja (keputusan Anggra,
   20 Nov). `ENDPOINT.md` coora-backend saat ini memakai Custom Go Auth email/password
   (`/auth/register`, `/auth/login`), sedangkan OAuth Google backend hanya untuk Drive
   (`drive.file`, `/google/oauth/*`). Perlu keputusan Art/Andika: tambah Google Sign-In
   yang menerbitkan token Coora, atau desain kembali ke email/password. PRD/TRD masih
   menulis penyedia login sebagai keputusan terbuka; tidak disunting di PR ini.
2. **Endpoint agregasi beranda.** Belum ada endpoint lintas workspace untuk tugas milik
   user, jadwal terdekat dan hambatan. Saat ini tugas hanya per workspace
   (`/workspaces/:id/tasks`, tanpa filter assignee) dan blocker per workspace
   (`/workspaces/:id/checkins/blockers`). Notifikasi sudah lintas workspace
   (`/notifications` dengan `unread_count`) dan dipakai untuk badge Notifikasi.
3. **Masa berlaku undangan:** backend default `expires_in_hours` 72; wireframe W-04 masih
   contoh tanggal. UI harus menampilkan masa berlaku aktual dari respons.
4. **Voice:** indikator "orang di voice" dan voice bar bergantung pada LiveKit/WebSocket
   yang di backend masih TODO non-Vercel.
5. Matriks role koordinator/anggota untuk isi "Butuh perhatian" belum dikunci (TRD).

## Verifikasi

- Visual dicek lewat screenshot FigCraft per layar dan per komponen; file disimpan.
- Kontras dihitung dengan skrip luminans WCAG (Node) untuk semua pasangan token di atas.
- Kontrak API dicek dengan membaca `ENDPOINT.md` coora-backend main via GitHub API
  pada 20 Nov 2026; catatan backend PR #13–#16 di vault dibaca sebelum menulis.
- Tidak ada kode Flutter, tidak ada uji pengguna, tidak ada uji di perangkat.
- Validasi catatan: `py -3 tools/check_vault.py` dan `git diff --check` pada PR ini.

## Keterbatasan dan handoff

- File .figcraft hanya di laptop Anggra; bagikan ke tim (atau ekspor PNG/PDF) sebelum
  dipakai untuk proposal/video.
- Logo Google di F-01 masih slot kosong: pakai aset resmi Google, jangan digambar ulang.
  Logo Coora masih tanda sementara. Versi HP F-02/F-03 dan mode gelap belum dibuat.
- Untuk Art/Andika: putuskan konflik login (1) dan kebutuhan endpoint agregasi (2)
  sebelum frontend mengimplementasikan F-01 dan F-03.
- Langkah UI berikutnya yang diusulkan: navigasi di dalam workspace (Ringkasan, Chat,
  Voice, Tugas, Kalender, File), lalu handoff komponen ke Flutter.
