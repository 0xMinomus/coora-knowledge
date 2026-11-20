# Scope semifinal dan tiga paket final disetujui Andika

- Waktu UTC: 2026-11-20T06:24:45.047245+00:00
- Area: pm
- Status: disetujui Andika pada 20 November 2026; target build, bukan bukti selesai
- Branch: memory/pm/approved-scope-20261120
- Referensi kode: Persetujuan pengguna atas kandidat pada PR 10; belum implementasi produk
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Setelah rekomendasi AI, template proyek dan ekspor laporan, Andika menjawab
“Boleh dah, jadiin 1 tabel”. Ini menetapkan pemilihan ketiga paket final,
melanjutkan keputusan bahwa pengingat dan pemantauan progres termasuk semifinal.

| Fase | Fitur/task | Target penerimaan |
| --- | --- | --- |
| Semifinal | Login, workspace, undangan | Dua akun masuk/bergabung, nonanggota ditolak |
| Semifinal | Kanban | CRUD tugas, pemilik, deadline, tiga status; persisten setelah reload |
| Semifinal | Chat | Dua pengguna bertukar pesan, riwayat tersimpan, reconnect jelas |
| Semifinal | Kalender bersama | Buat/edit jadwal kelompok dan tampilkan deadline tugas |
| Semifinal | Pengingat otomatis dan pusat notifikasi | Pengingat terjadwal ke pemilik, read/unread dan tautan tugas; perubahan deadline diperhitungkan, tugas selesai berhenti diingatkan, retry tidak dobel |
| Semifinal | Check-in progres dan hambatan | Progres/kendala/kebutuhan bantuan per tugas; koordinator menindaklanjuti dan hambatan dapat diselesaikan |
| Semifinal | Voice room | Dua pengguna join, bicara, mute, leave |
| Semifinal | File Google berizin | Editing Docs/Sheets/Slides di Coora dibuktikan sesuai abstrak |
| Final 1 | AI ringkasan rapat dan tindak lanjut | Consent, audio Gemini, ringkasan/usulan, review/edit/terima/tolak; usulan disetujui masuk Kanban tanpa duplikasi; kuota dan cleanup |
| Final 2 | Template proyek kuliah | Buat/simpan/pakai ulang template struktur dan tugas; tanggal mulai mengatur deadline relatif; preview dan workspace baru yang persisten serta terisolasi |
| Final 3 | Ekspor laporan proyek | Pilih periode/isi, preview rekap tugas/pemilik/status/deadline/link hasil, unduh PDF/CSV sesuai izin workspace |

Paket final ini menggantikan pembagian tiga kandidat lama pada
[[Coora - Roadmap Semifinal dan Final]]: review/approval bukan lagi paket final terpisah,
melainkan bagian Final 1. Voting tidak dipilih. Usulan PR 8/9 untuk menunda
pengingat atau progres ke final tidak berlaku. Catatan keputusan ini menjadi rujukan
terbaru untuk rekonsiliasi dokumen inti; PRD/TRD/roadmap belum disunting dalam PR catatan ini.

Template dan ekspor adalah perluasan yang disetujui pengguna, bukan fitur tertulis
pada PDF abstrak. PDF tetap tidak diubah. Template tidak menyalin chat, anggota,
OAuth/token atau isi file Google pribadi. Laporan berisi data aktual berizin dan tautan
hasil; tidak otomatis membuka izin file Google atau menilai kualitas kontribusi.

Siapkan desain/kontrak/rencana tes sebelumnya, sisakan implementasi substantif tiga paket
final yang benar-benar belum selesai untuk Final Day. Jangan menyelesaikan lalu hanya
menonaktifkan fitur. Sesuaikan detail beban dengan durasi build resmi ketika diketahui.
Acuan: [[PRD]], [[TRD]], [[Coora - Draf Abstrak]], [[Coora - Protokol Memori Bersama]].

## Verifikasi

Basis origin/main 209a4c2 setelah fetch. Ini merekam keputusan pengguna,
bukan pengujian atau bukti implementasi. Validasi catatan: tools/check_vault.py
dan git diff --check pada PR ini. Tidak mengubah AGENTS, PDF atau kode produk.

## Keterbatasan dan handoff

Tim menggunakan tabel ini sebagai scope yang dipilih, lalu merinci acceptance,
kontrak, pembagian kerja dan kelayakan durasi. Konsolidasi PRD/TRD/roadmap
harus melalui PR khusus terkoordinasi; catatan sesi lama tetap riwayat dan
jangan dijadikan keputusan terbaru. Tidak ada hasil uji pengguna baru.
