# Revisi Andika 24 November untuk UI Coora

- Waktu UTC: 2026-11-24T06:18:03.152846+00:00
- Area: frontend
- Status: live di Vercel produksi dari commit `ebb2994`; PR kode terbuka, belum merged ke `main`
- Branch: memory/frontend/revisi-20261124
- Referensi kode: `coora-frontend` commit `ebb2994`, PR [#5](https://github.com/0xMinomus/coora-frontend/pull/5), basis `add154d`
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Sumber: PDF "Daftar Revisi Coora untuk Anggra" dari Andika, 24 November 2026, 17 butir. Semua butir dikerjakan.

- **Sidebar:** lebar bisa ditarik (224 sampai 380 px) dan disembunyikan menjadi rel ikon. Daftar workspace dan tiap submenu bisa dibuka-tutup.
- **Penanda:** submenu Tugas menampilkan angka hambatan. Kalender dan Voice menampilkan titik bila ada agenda atau orang di voice.
- **Sidebar bawah:** Pengaturan berada di atas profil statis. Logo membuka Beranda.
- **Beranda:** ringkasan jumlah tugas di pembuka dihapus. Bagian bawah berisi Aktivitas terbaru dan Cara kerja di Coora.
- **Teks:** pemisah `·` diganti kalimat biasa di seluruh aplikasi.
- **Kontrol:** angka yang perlu ditindaklanjuti berwarna merah dan tab terpilih biru penuh. Filter Notifikasi, Kalender saya, dan tampilan Minggu/Bulan memakai kontrol yang sama, dan dropdown bergaya Coora.
- **Kalender:** satu tanggal acuan dipakai untuk Minggu dan Bulan. Sebelumnya, beralih ke Minggu dari Bulan November melompat ke 26 Oktober-1 November.
- **Undangan:** tombol Buat link baru dihapus. Setelah workspace dibuat, modal langsung membuat link berlaku 3 hari yang siap disalin.
- **Simpan perubahan:** tombol nonaktif sampai ada perubahan, di profil, info workspace, dan edit tugas.
- **Pengaturan:** berisi Profil, Tampilan (Kurangi animasi, Ringkas sidebar), Notifikasi, dan Keluar. Ganti nama tampilan kini hanya di sini.
- **Data demo:** ditambah 3 notifikasi contoh, dan nama workspace demo menjadi "RPL Kelompok 3".

Keputusan atas konflik: revisi 2 menyarankan logo sebagai tombol sembunyikan sidebar, sedangkan revisi 17 meminta logo membuka Beranda. Logo dibuat membuka Beranda, dan sidebar disembunyikan lewat tombol tersendiri di sebelahnya.

## Verifikasi

- `flutter analyze`: tidak ada masalah.
- `flutter test`: 3 tes lolos.
- Build `--wasm --no-wasm-dry-run --no-web-resources-cdn --tree-shake-icons` dengan `COORA_DEMO=true`: sukses.
- Uji otomatis Edge headless di build lokal dan di URL produksi: 22 dari 23 cek revisi lolos, tanpa error console.
  - Cek yang gagal adalah pengukuran lebar sidebar, karena skrip tidak menemukan elemen yang diukur.
  - Tangkapan layar menunjukkan sidebar melebar dari 256 ke 336 px saat ditarik.
- Deploy produksi ke `https://coora-workspace.vercel.app` dari salinan build tanpa `.env.local`: sukses.

Lighthouse halaman login di produksi, dijalankan dari laptop Anggra:

| Perangkat | Performance | Accessibility | Best Practices | SEO |
|---|---|---|---|---|
| Desktop | 94 | 100 | 100 | 100 |
| Mobile | 89, 82, 87, 84 | 100 | 100 | 100 |

Sebelum revisi ini, mobile di produksi 91-92. Penurunannya belum ditelusuri.

## Keterbatasan dan handoff

- PR #5 belum di-merge. Produksi lebih baru daripada `main`, jadi deploy dari `main` akan menimpa revisi ini.
- Performance mobile turun di bawah 90 dan perlu ditelusuri.
- Halaman Pengaturan dan halaman workspace di HP belum dites.
- Penanda Chat belum ada karena belum ada data pesan belum dibaca.
- Browser yang sudah menyimpan data demo lama tetap menampilkan nama "RPL · Kelompok 3" sampai data uji di-reset.
