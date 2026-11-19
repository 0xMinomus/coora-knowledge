# AGENTS.md — Coora Student Space (STACK 2026)

Dokumen ini adalah panduan kerja otomatis untuk asisten AI di workspace **Coora STACK 2026**.

## Ringkasan Proyek

- **Proyek:** Coora Student Space (aplikasi web ruang kerja kolaborasi kelompok mahasiswa: Kanban, chat, voice room, Google Workspace integration, dan asisten AI opsional *human-reviewed*).
- **Kompetisi:** STACK 2026 (GDGoC ITB) — **Tim 0xAlpha** — **Case 1: Smarter Campus and Learning**.
- **Anggota:** I Komang Andika Putra, A.A. Anggra Krishna Dananjaya, Kadek Sabda Abilian, Art Darrell Ridel Rumagit.
- **Status saat ini (19 November 2026):** Pengguna melaporkan tim **lolos Semifinal** dan memasuki fase build. Stack acuan abstrak terakhir: **Flutter/Dart, Go, Supabase PostgreSQL**. Diputuskan dua repo kode (frontend/backend) + satu repo vault bersama; pengguna baru meminta saran environment, belum pembuatan repo. Uji Google Workspace dan voice/realtime sebelumnya dilaporkan berhasil; status produk terintegrasi belum diverifikasi. Rincian: `Coora - Environment Build dan Kolaborasi.md`.

## File Wajib Baca di Awal Percakapan Baru

Saat memulai sesi baru atau saat konteks proyek dibutuhkan, baca file-file utama di folder ini:

1. `Coora - Memori Proyek.md` — memori proyek, keputusan terbaru (v0.2), status abstrak, dan aturan lomba.
2. `PRD.md` — spesifikasi ringkas produk & peta seluruh catatan Obsidian (`Coora - *.md`).
3. `Coora - Draf Abstrak.md` — salinan lokal teks abstrak Google Docs terkini (`1H6B-nWIKqCgIVRTQubHWkpY2UTS-3kum3HW9H_QZ9Ws`) & hitungan kata.
4. `Coora - Penilaian Proyek.md` — riwayat skor simulasi abstrak, audit rubrik, dan checklist submission.
5. `Coora - Limitasi dan Risiko.md` — tracker limitasi, risiko teknis, dan keputusan terbuka (`LR-01` s.d. `LR-09`).
6. `Coora - Survei Mahasiswa.md` — perbaikan Google Form survei dan catatan rekap data responden nyata.
7. `Handbook STACK 2026.pdf` — sumber resmi syarat dan rubrik penilaian lomba.
8. `Coora - Environment Build dan Kolaborasi.md` — keputusan repo, pembagian peran semifinal, rekomendasi environment, konteks AI bersama, dan kandidat pekerjaan Final Day. Bedakan keputusan pengguna dari usulan yang belum ditetapkan.

## Aturan Kerja Wajib

- **Bahasa:** Gunakan **bahasa Indonesia** untuk berdiskusi dan menulis catatan vault; gunakan **bahasa Inggris** yang alami dan jelas untuk dokumen submission lomba (abstrak, proposal, deck).
- **Kejujuran & Akurasi:** Pisahkan secara tegas antara fakta/data nyata, riset eksternal, pengamatan tim, rencana (`PRD v0.2`), dan hal yang belum diuji. Jangan mengklaim fitur rencana sudah selesai dan jangan pernah mengarang hasil survei atau menggeneralisasi sampel kecil.
- **Selalu Update Obsidian Vault:** Setiap ada perubahan Google Docs, pembaruan progres, keputusan tim, hasil uji, atau perubahan skor simulasi, **wajib langsung perbarui** file Markdown terkait (`Coora - Memori Proyek.md`, `Coora - Penilaian Proyek.md`, `Coora - Limitasi dan Risiko.md`, `Coora - Draf Abstrak.md`, `Coora - Survei Mahasiswa.md`, dll.) dan jaga tautan `[[WikiLink]]` tetap sinkron.
- **Build & konteks bersama:** Gunakan satu vault sebagai acuan keputusan produk; jangan memelihara salinan PRD manual di dua repo kode. Satu vault tidak menyinkronkan percakapan AI otomatis. Catat versi kode, hasil uji, serta pekerjaan yang belum selesai; pertahankan 2–3 pekerjaan substantif Final Day sesuai scope yang disepakati. Daftar FD-01–FD-03 pada catatan environment masih usulan.
- **Bagian 3 Abstrak:** Jangan mengubah atau mengisi `3. Supporting Observations or Evidence` sebelum ada data nyata dan instruksi eksplisit dari pengguna.
- **Google Docs Abstrak:** Gunakan plugin/skill `gdocs` pada dokumen `1H6B-nWIKqCgIVRTQubHWkpY2UTS-3kum3HW9H_QZ9Ws` (`--tab t.0`) dengan pembaruan granular agar gaya font (`Google Sans`), warna heading (`#1a73e8`), dan hyperlink `[1]–[11]` tetap terjaga. Sebelum ekspor PDF final, pastikan baris catatan `Current word count` dihapus dan panjang Bagian 1–7 tetap di rentang **300–500 kata**.
