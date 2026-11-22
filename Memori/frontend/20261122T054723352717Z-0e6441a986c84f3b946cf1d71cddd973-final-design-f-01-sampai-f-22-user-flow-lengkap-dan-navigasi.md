# Final design F-01 sampai F-22, user flow lengkap, dan navigasi workspace

- Waktu UTC: 2026-11-22T05:47:23.352717+00:00
- Area: frontend
- Status: desain final versi Anggra (UI/UX) untuk semua layar semifinal; belum diimplementasikan di Flutter dan belum diuji pengguna. Navigasi workspace adalah usulan frontend, belum dibahas tim.
- Branch: memory/frontend/ui-desain-20261122
- Referensi kode: Belum ada kode FE; desain di file FigCraft lokal Anggra. Kontrak API dicek terhadap coora-backend main `57aba8f` (#10)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · lanjutan dari [[20261120T094835394545Z-eba3bcd6b598422a9a6c5124663f540b-desain-ui-user-flow-wireframe-design-system-dan-final-berand]]

## Konteks dan perubahan

Sesi UI/UX 22 November 2026 atas arahan Anggra, dibantu Claude (AI) di Claude Code
untuk menyusun flow, layar final dan pemetaan API di FigCraft. Material bantuan AI ini
perlu masuk deklarasi kompetisi. File desain masih
`coora-workspace/Coora - User Flow dan Wireframe Beranda.figcraft` di laptop Anggra
(tidak di-commit); PNG tiap layar di `coora-workspace/ekspor/`.

### Revisi F-01 Masuk

Panel kanan v1 (kartu komponen berserakan) dinilai Anggra kurang meyakinkan.
Diganti pola tanya-jawab: headline "Nggak perlu tanya ulang di grup chat." dan tiga
pasangan pertanyaan khas grup chat → kartu jawaban fitur nyata (papan tugas + check-in,
kalender bersama + voice, file Google), plus catatan izin Google di sisi kiri.
v1 dihapus atas persetujuan Anggra. Logo Google tetap slot kosong (pakai aset resmi).

### Page 01 · User Flow dilengkapi untuk semua fitur

- **01 Masuk dan bergabung:** jalur A (daftar sendiri) dan B (dari undangan), kini
  menunjuk ID layar F-01 sampai F-12.
- **02 Kolaborasi harian (semifinal):** lane C sesi/akun, D papan tugas, E chat, F voice,
  G kalender, H pengingat dan notifikasi, I check-in/hambatan, J file Google,
  K kelola workspace.
- **03 Paket Final Day:** lane L ringkasan AI, M template proyek, N ekspor laporan.
- **04 Peta layar dan API:** tabel F-01 sampai F-22 dan F-30 sampai F-33 berisi lane,
  endpoint utama (prefix /api/v1 tidak ditulis) dan catatan implementasi.
- Node alur dibuat sebagai komponen `Alur/*` (layar final, belum final, keputusan,
  sistem, error, mulai, selesai) dengan properti teks Jenis/Judul/Keterangan.

### Page 04 · Final Design (desktop 1440 × 900, HP 390 × 844)

| Baris | Layar |
|---|---|
| Inti | F-01 Masuk · F-02 Beranda baru daftar · F-03 Beranda sudah berjalan |
| Jalur A | F-04 Modal buat workspace · F-05 Modal undang anggota · F-06 Modal hubungkan Google (dipakai juga jalur B) · F-07 Modal buat tugas pertama (langkah Google boleh ditunda) |
| Jalur B | F-08 HP halaman undangan · F-09 HP undangan tidak berlaku · F-10 HP masuk dari undangan · F-11 Beranda dari undangan · F-12 Workspace ringkasan (file "butuh akses" bila Google belum terhubung) |
| Di dalam workspace | F-13 Papan tugas · F-14 Detail tugas (koordinator) · F-14b Isi check-in (pemilik tugas) · F-15 Chat kelompok · F-16 Voice room |
| Lanjutan | F-17 Kalender kelompok · F-18 Modal jadwal (state error validasi) · F-19 Pusat notifikasi · F-20 File kelompok dan editor · F-21 Pengaturan workspace (koordinator) · F-22 Menu profil |

- Data sintetis konsisten antar layar: "hari ini" Jumat 20 Nov 2026, workspace
  RPL · Kelompok 3, Dewi koordinator, Bayu anggota yang baru bergabung, Raka punya
  hambatan di tugas ERD. Bukan data pengguna asli.
- Kerangka `_Shell workspace · Dewi` di samping kiri dipakai untuk menduplikat layar
  workspace baru. Layar milik Google (halaman izin OAuth, Google Picker) tidak digambar.

### Keputusan navigasi di dalam workspace (revisi Anggra, dua tahap)

1. Tab pil di bawah header (usulan F-12 sebelumnya) **ditolak**: bertumpuk dengan pill
   filter di papan tugas.
2. Rail kanan sempat dicoba lalu **ditolak** juga, supaya pengguna tidak bingung dengan
   dua tempat navigasi.
3. **Final:** menu fitur menjadi submenu di sidebar kiri, menjorok di bawah nama
   workspace yang sedang dibuka: Ringkasan, Chat, Tugas, Kalender, File, Voice, Atur.
   Hanya item aktif yang disorot; item workspace induk tidak lagi disorot.
   Komponen set `Menu workspace (sidebar)` dengan properti Aktif, dipasang di shell
   dan F-12 sampai F-21 (F-19 notifikasi lintas workspace tanpa submenu).

Implikasi Flutter: submenu muncul hanya untuk workspace yang dibuka, sehingga routing
perlu menyimpan workspace aktif plus fitur aktif (misalnya `/w/:id/tugas`).
Ini usulan, belum keputusan tim.

## Konflik dan keputusan terbuka

1. **Pratinjau undangan publik belum ada.** F-08/F-09 butuh nama workspace, pengundang,
   jumlah anggota dan status berlaku sebelum pengguna login. Di `ENDPOINT.md`
   `57aba8f` undangan hanya punya GET/POST/DELETE per workspace (Member/Owner) dan
   `POST /invitations/accept` (Auth). Perlu endpoint publik baru dari backend, atau
   desain F-08 diubah agar tidak menampilkan detail sebelum login.
2. **FR-19 koordinasi waktu:** backend sudah punya `/workspaces/:id/availabilities`
   (slot available/maybe/unavailable), tetapi PRD masih menulis mekanisme
   polling/availability belum dipilih. Layar F-17/F-18 belum memetakan endpoint ini.
3. **Paket Final 1–3** (F-30 ringkasan AI dengan consent, F-31 tinjau ringkasan dan
   usulan, F-32 template proyek, F-33 ekspor laporan) baru rancangan flow; belum ada
   endpoint. FD-01–FD-03 masih kandidat menurut AGENTS.md.
4. Matriks role untuk isi "Butuh perhatian" anggota biasa (semua hambatan atau milik
   sendiri) belum dikunci; ini masih sama dengan catatan 20 Nov.

## Verifikasi

- Tiap layar dicek lewat screenshot FigCraft setelah dirakit; file disimpan dan PNG
  diekspor ulang setelah revisi navigasi.
- Kontras: tanggal di luar bulan pada F-17/F-18 semula 4,03:1, diganti `text/secondary`
  (sekitar 6:1) berdasarkan hitungan luminans WCAG.
- Endpoint di tabel 04 dicocokkan dengan `ENDPOINT.md` coora-backend main
  (dibaca 21 Nov dan dicek ulang 22 Nov pada `57aba8f` untuk undangan dan availability).
- Tidak ada kode Flutter, uji pengguna, maupun uji di perangkat.
- Validasi catatan: `py -3 tools/check_vault.py` dan `git diff --check` pada PR ini.

## Keterbatasan dan handoff

- File .figcraft dan PNG hanya di laptop Anggra; bagikan ke tim sebelum dipakai di
  proposal/video atau handoff Flutter.
- Belum didesain: modal buat/tautkan file Google dari F-20, state pratinjau baca saja
  F-20, versi HP F-11/F-12/F-15, F-30 sampai F-33, mode gelap.
- Untuk backend (Art/Andika): putuskan celah 1 (pratinjau undangan) dan arah FR-19
  sebelum frontend mengimplementasikan F-08/F-09 dan kalender.
- Ekspor token warna ke Dart masih ditahan sampai Anggra menyatakan palet final.
