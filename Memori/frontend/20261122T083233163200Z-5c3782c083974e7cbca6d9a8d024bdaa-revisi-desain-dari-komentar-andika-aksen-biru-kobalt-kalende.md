# Revisi desain dari komentar Andika: aksen biru kobalt, kalender time blocking, tujuh layar baru

- Waktu UTC: 2026-11-22T08:32:33.163200+00:00
- Area: frontend
- Status: revisi desain selesai di file Anggra; 17 komentar Andika dibalas dan ditandai selesai di file
- Branch: memory/frontend/voice-discord-20261122
- Referensi kode: file desain lokal Anggra (`Coora - User Flow dan Wireframe Beranda.figcraft`); tidak ada kode
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T070327221446Z-11b48f34f06947058649537791933e44-desain-voice-room-ala-discord-kamera-dan-berbagi-layar-f-16-|catatan voice room]]

## Konteks dan perubahan

Andika memberi 17 komentar di salinan file desain (`...(commented).figcraft`, isinya identik dengan
file utama selain komentar). Anggra meminta semua revisi diterapkan. Revisi dikerjakan di file
berkomentar, komentar dibalas dan di-resolve, lalu disimpan menimpa file utama.

**Warna aksen (berlaku ke semua layar).** Andika minta aksen lain yang lebih masuk tanpa menyebut warna;
Anggra memilih biru kobalt. Ditambah ramp primitif `kobalt/50`–`kobalt/900` (500 = `#3D63DD`, label putih
5,2:1). Token dialihkan: `action/primary` → kobalt/500 (hover 600, pressed 700), `action/on-primary` →
putih, `accent/subtle` → kobalt/50, `accent/default` → kobalt/200, `accent/strong` → kobalt/500,
`accent/text` → kobalt/700. `status/success` tetap hijau telur asin supaya status sukses beda dari aksen.
Section Warna di design system diperbarui (kartu ramp kobalt, label pemetaan token).

**Revisi per layar.**
- F-01 dan F-10: catatan izin Google dihapus.
- F-05 dan F-21: "Buat link baru" jadi "Atur link"; panelnya di F-05b (masa berlaku 1/3/7/30 hari,
  cabut link, buat link baru yang mencabut link lama).
- F-06: judul jadi "Hubungkan dengan Google Workspace".
- F-07: pemilik jadi dropdown daftar anggota dengan avatar; deadline punya tombol kalender.
  F-07b menampilkan pemilih tanggal + jam.
- F-11b (baru): beranda Bayu setelah semua langkah awal selesai.
- F-12: kartu "Minggu ini" (strip 7 hari, penanda jadwal/deadline, acara berikutnya).
- F-15: pesan milik sendiri rata kanan dengan gelembung biru; komponen baru "Pesan chat · sendiri".
- F-17: kalender jadi tampilan minggu bergaya time blocking (blok setinggi durasi, deadline di baris
  atas, garis waktu sekarang, pilihan Minggu/Bulan). F-18 memakai latar kalender baru.
- F-20: daftar file 240 px, editor lebih besar, tombol maximize; F-20b layar penuh.
- F-21b (baru): konfirmasi hapus workspace dengan mengetik nama workspace.
- F-21c (baru): halaman Anggota dan peran dari tautan "Atur peran".
- F-22: menu profil tinggal Ubah nama tampilan, Pengaturan, Keluar; F-23 (baru) Pengaturan akun
  (profil, akun Google + putuskan koneksi, notifikasi, zona waktu).
- Ikon baru di design system: `maximize`, `minimize`.
- Page 01: tabel peta layar jadi 35 baris; node lane C dan K menunjuk F-05b, F-21b, F-21c, F-23.
  Celah backend baru dicatat: preferensi notifikasi per pengguna (F-23) belum punya endpoint.

## Verifikasi

- Tiap layar baru/berubah dicek lewat screenshot FigCraft; beberapa perbaikan tata letak dilakukan
  (lebar popover kalender, kolom tabel F-21c, posisi menu profil F-22, konsistensi tanggal F-11b).
- Analisis file (`figcraft-cli convert` ke JSON) memastikan semua warna telur asin dipakai lewat token,
  kecuali beberapa avatar F-16 dan satu teks F-01 yang dialihkan manual ke kobalt.
- Kontras dari nilai token (bukan pengukuran ulang tiap layar): putih di atas kobalt/500 5,2:1,
  kobalt/700 di atas putih 8,2:1.
- PNG semua layar F-01–F-23 dan user flow 01–04 diekspor ulang ke `coora-workspace/ekspor/`.
- Tidak ada kode Flutter atau uji pengguna.

## Keterbatasan dan handoff

- Komentar Andika berada di file Anggra; Andika perlu menerima file terbaru untuk melihat balasannya.
- Endpoint backend belum ada untuk preferensi notifikasi (F-23); peran koordinator/anggota memakai
  `PATCH, DELETE /workspaces/:id/members/:userId` yang sudah ada.
- Lane user flow belum punya node khusus untuk F-07b, F-11b, F-20b; rujukannya ada di tabel peta layar.
- Ekspor token warna ke Dart masih menunggu konfirmasi bahwa palet kobalt final.
