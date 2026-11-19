# Coora — Rencana dan Validasi

19 November 2026 · [[PRD]] · [[TRD]] · [[Coora - Roadmap Semifinal dan Final]].
Pelaksanaan baru boleh dinyatakan selesai setelah ada bukti dan commit yang dapat ditelusuri.

## Rencana QA Abi

Susun acceptance saat desain/kontrak, uji satu core flow sebelum seluruh layar selesai.
Gunakan dua pengguna dan dua workspace untuk menguji akses, persistensi, update bersamaan,
undangan invalid, reconnect, chat, Google permissions, microphone dan kalender/timezone.
Catat ID uji, tanggal, versi FE/BE, browser/environment, langkah, expected/actual,
severity, bukti dan status perbaikan. QA tidak menjanjikan “nol bug”.

## Validasi manfaat berdasarkan abstrak final

Bandingkan workflow mahasiswa sekarang dengan Coora dalam skenario sebanding.
Ukur (1) waktu sampai sepakat pada jadwal rapat, (2) waktu menemukan pemilik tugas,
deadline dan follow-up, (3) akurasi jawaban dan keberhasilan tugas.
Tetapkan titik awal/akhir ukur, kondisi, participant count dan urutan penggunaan alat.
Bila memungkinkan, variasikan urutan untuk mengurangi efek latihan.
Kumpulkan feedback UX tanpa menggiring. Belum ada hasil ukur baru pada sesi ini.
Gunakan data sintetis untuk demo; keterlibatan partisipan nyata memerlukan persetujuan.

## Format bukti

Buat catatan unik di Memori/qa melalui tools/new_memory.py, tautkan [[PRD]]/[[TRD]],
PR kode, versi yang diuji dan keterbatasannya.
Jangan menulis serentak di satu tabel log pusat.
