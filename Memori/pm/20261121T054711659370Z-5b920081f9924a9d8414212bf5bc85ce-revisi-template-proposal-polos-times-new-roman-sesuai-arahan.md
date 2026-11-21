# Revisi template proposal polos Times New Roman sesuai arahan Andika

- Waktu UTC: 2026-11-21T05:47:11.659370+00:00
- Area: pm
- Status: revisi artefak lokal selesai dan diverifikasi; tetap placeholder, belum siap submission
- Branch: memory/pm/proposal-tnr-20261121
- Referensi kode: Menggantikan desain artefak PR knowledge 19; tidak mengubah kode produk
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika menolak desain template sebelumnya karena terasa seperti keluaran AI dan meminta
format biasa, tanpa warna, Times New Roman, tetap profesional. Arahan ini menjadi acuan
untuk template proposal sesi ini; jangan mengembalikan gaya sans serif dan arsiran tabel sebelumnya.
Referensi pekerjaan awal: PR knowledge https://github.com/0xMinomus/coora-knowledge/pull/19.

Dibuat ulang sebagai proposal konvensional: cover rata tengah, heading 12 pt tebal,
isi Times New Roman 12 pt, paragraf rata kanan kiri, metadata rata kiri, nomor halaman di tengah,
serta hanya dua tabel sederhana dengan garis hitam dan tanpa arsiran. Tidak ada header dekoratif.
Tetap A4, spasi 1.15 dan margin 2.5 cm sesuai saran handbook. Struktur wajib lengkap
dengan Lorem ipsum; 8 halaman isi, cover, referensi dan lampiran deklarasi placeholder
(11 halaman total). Tugas Final Day dan disclosure AI tetap berada di halaman isi.

Artefak baru lokal pada `coora-workspace/deliverables/proposal-template-20261121/`:
- `Coora_Proposal_Template_Times_New_Roman.docx`.
- `Coora_Proposal_Template_Times_New_Roman.pdf`.

Tidak menimpa berkas versi sebelumnya; gunakan berkas Times New Roman untuk revisi berikutnya.
Aturan isi bersumber dari gambar pengguna serta handbook lokal yang sudah dibaca pada sesi awal.
Tidak mengubah PRD/TRD, AGENTS.md, PDF acuan, scope atau kode produk.

## Verifikasi

- Render memakai python-docx dan `render_docx.py --emit_pdf` dari bundled runtime Codex.
- Ekspor pertama mengganti font menjadi Liberation Serif; diperbaiki dengan konfigurasi fontconfig
  sementara yang menunjuk font Times New Roman yang sudah terpasang di laptop. Tidak menginstal font baru.
- PDF akhir diverifikasi memakai pdfplumber: semua font teks tertanam sebagai
  TimesNewRomanPSMT atau TimesNewRomanPS-BoldMT; semua teks berwarna hitam.
- Semua 11 PNG halaman akhir diperiksa; tidak ada overlap atau clipping.
- Pemeriksaan OOXML: semua section A4 dengan margin 2.5 cm, body 12 pt, spasi 1.15,
  dan tidak ada elemen arsiran pada dokumen; lulus.
- Jumlah halaman 11, terdiri dari 8 isi dan 3 halaman di luar isi; batas karakter terlihat lulus.
- SHA-256 DOCX: `1bb3b6e45deb8c0a8eb2a8e3828986c3e0e65b716a3785ae96f9d014eaae2a2c`.
- SHA-256 PDF: `c7adc54cdb9d2fa00567ab812932865bc19027254fca4d09e49cbbf247fb3809`.
- Validasi vault dan diff dijalankan sebelum commit; hasil pada log publikasi sesi.

## Keterbatasan dan handoff

Isi masih Lorem ipsum dan referensi placeholder, bukan klaim riset/progres. Formulir deklarasi
resmi panitia tetap perlu menggantikan placeholder dan ditandatangani. Setelah mengisi,
periksa ulang batas maksimum 10 halaman isi dan hasil ekspor. Artefak biner tetap lokal,
PR hanya berisi catatan sesi. Bantuan Codex pada struktur, format dan QA perlu diungkapkan
sesuai pemakaian final. Belum ada konfirmasi Andika menerima hasil revisi ini.
