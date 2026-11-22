# Desain voice room ala Discord, kamera dan berbagi layar F-16 sampai F-16d

- Waktu UTC: 2026-11-22T07:03:27.221446+00:00
- Area: frontend
- Status: desain final versi pertama; fitur kamera dan berbagi layar untuk fase setelah semifinal
- Branch: memory/frontend/voice-discord-20261122
- Referensi kode: PRD FR-20/FR-21 (PR #26, merged `105404a`); file desain lokal Anggra, belum ada kode Flutter
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T062905975255Z-50a6bec0682d46e78c5facc306044573-usulan-kamera-dan-berbagi-layar-voice-hapus-ekspor-laporan-d|catatan usulan kamera dan layar]]

## Konteks dan perubahan

Anggra melaporkan PR #26 (usulan FR-20 kamera, FR-21 berbagi layar, dan penghapusan ekspor laporan)
sudah disetujui. Ia meminta user flow diperbarui dulu, lalu desain kamera dan berbagi layar,
serta tata letak voice room dibuat mirip Discord. Semua perubahan ada di
`Coora - User Flow dan Wireframe Beranda.figcraft` (lokal Anggra); PNG di `coora-workspace/ekspor/`.

**Page 01 User Flow, lane F diperluas (380 → 1100 px), lane G sampai K dan section 03/04 digeser turun.**
- Sub-alur Kamera (FR-20): klik Kamera dari bar kontrol F-16 atau voice bar → izin kamera peramban →
  ditolak: F-16d kamera diblokir (audio tetap jalan) / diizinkan: LiveKit kirim video (tidak direkam) →
  F-16b kamera aktif → matikan kapan saja.
- Sub-alur Berbagi layar (FR-21): klik Bagikan layar → peramban mendukung? (tidak: tombol nonaktif
  dengan keterangan) → dialog pilih layar/jendela/tab milik peramban (tidak digambar) → batal atau
  LiveKit kirim video layar → F-16c berbagi layar → berhenti, kembali ke grid.
- Node F-16 lama diperbarui (bar kontrol mic, kamera, layar, keluar); node "Bisukan atau aktifkan" jadi layar final.
- Tabel peta layar section 04: baris F-16b, F-16c, F-16d ditambah; catatan F-16 diganti.

**Page 03 Design System.**
- Ikon baru (penanda, implementasi tetap Lucide): `video`, `video-off`, `screen-share`, `mic-off`, `phone-off`.
- Komponen Voice bar (sidebar) mengikuti panel suara Discord: tombol putus (phone-off) di baris status,
  lalu tiga tombol ikon setara lebar: mic, kamera, layar. Label teks "Bisukan/Aktifkan" dihapus;
  status dibaca dari ikon dan warna. Warnanya mode terang (bukan lagi `bg/inverse`). Teks ruang
  di voice bar kini hanya nama workspace ("RPL · Kelompok 3"); jumlah peserta cukup di bar atas voice room,
  karena teks panjang terpotong di lebar 154 px.
- Komponen set "Menu workspace (sidebar)" dipindah dari page 04 ke kartu "Navigasi sidebar dan voice bar"
  di section 05; 14 instance di page 04 tetap terhubung. Deskripsi kartu menjelaskan properti Aktif. Instance Voice bar hanya ada di keluarga F-16 dan contoh design system.

**Page 04 Final Design, baris y3400.**
- F-16 Voice room dirombak dengan tata letak ala Discord, tetap mode terang (Anggra menolak versi gelap
  pertama): panggung `bg/subtle`, bar atas berisi nama ruang, jumlah peserta, durasi, dan chip
  "Audio dan video tidak direkam"; tile peserta 16:9 (476 × 268, `bg/surface` + garis `border/default`)
  dengan avatar di tengah dan label nama di kiri bawah; peserta yang bicara diberi garis `accent/strong`
  3 px; bar kontrol bulat putih di tengah bawah (mic, kamera, layar, pemisah, putus merah) dengan tooltip
  gelap "Nyalakan kamera" untuk menunjukkan tombol ikon punya label saat hover. Tombol aktif memakai
  `accent/default`, mic dibisukan memakai `status/danger-bg` + ikon merah.
- F-16b kamera aktif (x7700): tile Dewi berisi video (siluet placeholder) dengan label nama gelap agar
  terbaca di atas video; tombol kamera hijau telur asin = menyala.
- F-16c berbagi layar (x9240): sorotan besar berisi jendela dokumen yang dibagikan, lencana LIVE dan
  "Layar Dewi", banner "Kamu sedang berbagi jendela ini" + tombol "Berhenti berbagi", strip peserta
  176 × 99 di bawahnya; tombol layar hijau telur asin = sedang berbagi.
- F-16d kamera diblokir (x10780): toast merah muda di atas bar kontrol ("Kamera diblokir peramban",
  cara mengizinkan, tombol Coba lagi) dan titik merah pada tombol kamera.

## Verifikasi

- Tiap layar dicek lewat screenshot FigCraft setelah dirakit; F-16c sempat memotong strip peserta 5 px
  dan caption gambar tertimpa banner, keduanya diperbaiki (sorotan 778 × 438).
- Semua warna memakai variabel token/primitif yang sudah ada; tidak ada variabel baru.
- Versi gelap (`neutral/950`) sempat dibuat lalu diganti mode terang atas permintaan Anggra; ukuran tile
  diturunkan ke 476 × 268 karena grid 549 px memotong garis atas tile 1,5 px.
- Komponen Voice bar di sidebar juga dibuat terang atas permintaan Anggra: `bg/surface` + garis
  `border/default`, teks `text/primary`/`text/secondary`, titik terhubung `status/success`, tombol
  `bg/subtle`, tombol aktif `accent/default`. Deskripsi token `bg/inverse` tidak lagi menyebut voice bar.
- File disimpan; PNG diekspor ulang: F-16, F-16b, F-16c, F-16d, User flow 02, 03, 04 (1x).
- Tidak ada kode Flutter, uji kamera/berbagi layar, atau uji LiveKit.
- Validasi catatan: `py -3 tools/check_vault.py` dan `git diff --cached --check`.

## Keterbatasan dan handoff

- PRD di main masih menulis FR-20/FR-21 dan penghapusan ekspor laporan sebagai **pending**, padahal
  Anggra melaporkan PR #26 sudah disetujui. Pemutakhiran status itu butuh PR PRD terpisah.
- Belum digambar: state tombol layar nonaktif di peramban tanpa dukungan berbagi layar, versi HP voice room,
  serta kasus lebih dari satu orang berbagi layar (batas jumlah masih keputusan terbuka di PRD).
- Video di F-16b dan isi layar di F-16c adalah placeholder bentuk, bukan foto/tangkapan asli.
- Untuk frontend: kamera dan layar dikirim lewat SDK LiveKit memakai token `POST /voice/token`;
  token backend saat ini tidak membatasi jenis track (`canPublishSources` kosong).
