# Perbaikan warna font hitam pada template proposal

- Waktu UTC: 2026-11-21T05:58:04.967897+00:00
- Area: pm
- Status: revisi lokal selesai, perlu konfirmasi visual dari Andika di editor yang dipakai
- Branch: memory/pm/proposal-hitam-20261121
- Referensi kode: Revisi artefak lokal; tanpa perubahan kode produk
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika melaporkan font template Times New Roman sebelumnya masih terlihat berwarna.
Audit OOXML menemukan 270 definisi warna pada styles.xml, termasuk warna tema biru dan
warna lain di gaya bawaan; sembilan gaya dokumen yang dipakai sudah diatur hitam.
PDF sebelumnya telah dirender hitam, tetapi tampilan di editor Andika belum diketahui.

Semua definisi warna font OOXML dan seluruh run dokumen kini eksplisit `000000`,
termasuk gaya karakter/paragraf; warna aksen dan hyperlink tema juga diatur hitam.
Hasil lokal baru di `coora-workspace/deliverables/proposal-template-20261121/`:
`Coora_Proposal_Template_Times_New_Roman_Hitam.docx` dan PDF bernama sama.
Dokumen mempertahankan struktur, Times New Roman, format dan isi placeholder sebelumnya.
Terkait [[Coora - Roadmap Semifinal dan Final]] dan [[Coora - Protokol Memori Bersama]].

## Verifikasi

- Pemeriksaan XML semua definisi warna font adalah hitam eksplisit, serta seluruh run
  document/header/footer memiliki warna hitam eksplisit; lulus.
- PDF 11 halaman diperiksa melalui pdfplumber: seluruh karakter hitam dan font Times New Roman.
- Render 11 PNG dibandingkan piksel per piksel dengan versi Times New Roman sebelumnya;
  semuanya identik. Pemeriksaan visual semua halaman versi sebelumnya dicatat pada PR #20.
- Validasi vault dan diff diperiksa sebelum commit.

## Keterbatasan dan handoff

Hasil editor yang dipakai Andika belum diverifikasi; minta konteks spesifik jika masih
berwarna. Artefak biner lokal dan tidak termasuk PR catatan. Isi dan referensi tetap
placeholder; deklarasi harus diganti dengan formulir resmi bertanda tangan.
