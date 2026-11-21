# Template proposal semifinal dengan placeholder dan pemeriksaan format

- Waktu UTC: 2026-11-21T05:40:17.239214+00:00
- Area: pm
- Status: template lokal selesai dan terverifikasi; isi masih placeholder, bukan proposal siap submission
- Branch: memory/pm/proposal-template-20261121
- Referensi kode: Basis vault 57f9fd1; artefak lokal DOCX dan PDF, tanpa perubahan kode produk
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika meminta template proposal sederhana, profesional, minim warna, berstruktur lengkap
dan mengikuti aturan; isi substantif diminta Lorem ipsum. Identitas proyek Coora Student Space,
tim 0xAlpha dan Case 1 dipertahankan, sementara narasi, anggota/peran dan tabel memakai placeholder.

Sumber aturan: gambar Proposal Requirements dari pengguna dan salinan read-only
`references/Handbook STACK 2026.pdf`, halaman PDF 12 (nomor tercetak 11), serta halaman PDF 9
(nomor tercetak 8) untuk deklarasi. Handbook menyebut template proposal tidak disediakan,
tetapi template Declaration of Originality akan diberikan terpisah. Halaman deklarasi buatan
sesi ini ditandai sebagai panduan penempatan, harus diganti formulir resmi bertanda tangan.
Ketersediaan formulir terbaru di kanal panitia belum diperiksa.

Artefak lokal di `coora-workspace/deliverables/proposal-template-20261121/`:
- `Coora_STACK_2026_Proposal_Template.docx` untuk diedit.
- `Coora_STACK_2026_Proposal_Template.pdf` untuk pratinjau.

Susunan: cover; 10 halaman isi bernomor 1–10; referensi; lampiran deklarasi placeholder.
Isi mencakup identitas/peran, masalah/pengguna/bukti/alternatif, solusi/scope/journey/pembeda,
fitur/arsitektur/alur/teknologi/data, milestone/progres/kontribusi/tugas Final Day,
validasi/manfaat/risiko/privasi/sustainability, sumber pihak ketiga dan bantuan AI material.
Disclosure ditempatkan pada halaman isi, bukan diperlakukan sebagai referensi bebas batas.
Format A4, body dan tabel Arial 11 pt, spasi 1.15, margin 2.5 cm; hitam dengan header tabel abu muda.
Tidak mengubah PRD/TRD, scope, AGENTS.md, sumber PDF atau Google Docs.

## Verifikasi

- Dibuat dengan python-docx dari bundled runtime Codex; dirender menggunakan `render_docx.py --emit_pdf`.
- Iterasi visual menghapus garis biru bawaan Title dan merapikan tab header/footer.
- Semua 13 PNG halaman final diperiksa secara visual; tidak ditemukan clipping, overlap atau tabel terpotong.
- Pemeriksaan pypdf: 13 halaman A4, footer Content 1 / 10 sampai Content 10 / 10,
  lalu halaman referensi dan deklarasi terpisah; lulus.
- Pemeriksaan OOXML melalui python-docx: semua section A4, keempat margin 2.5 cm,
  body 11 pt dan spasi 1.15; lulus.
- Pemeriksaan pdfplumber: seluruh karakter berada dalam batas horizontal dan vertikal halaman; lulus.
- SHA-256 DOCX: `6254109cfef7dc348e0a22bd6d14da8706b16891496677e3e244a7cf5325644b`.
- SHA-256 PDF: `04642b238eaa5c8f107e7f921c964ad372066b10591a8085d80f722528f7d5ba`.
- Validasi vault dan diff dijalankan sebelum commit; hasil pada log publikasi sesi.

## Keterbatasan dan handoff

Artefak biner hanya lokal, tidak diunggah ke repository dalam PR catatan rutin ini.
Tidak ada pengujian produk atau hasil riset baru. Lorem ipsum bukan data, bukti atau klaim progres.
Setelah diisi, hitung ulang halaman isi dan ekspor ulang PDF; pagination dapat berubah antar editor.
Ganti halaman deklarasi dengan formulir resmi, hapus label template/instruksi dan lengkapi tanda tangan.
Andika/tim tetap menentukan isi, scope dan pekerjaan Final Day aktual.
Codex membantu struktur, placeholder, formatting, pembuatan DOCX/PDF dan QA tampilan;
bantuan material ini perlu dicantumkan sesuai pemakaian final.
