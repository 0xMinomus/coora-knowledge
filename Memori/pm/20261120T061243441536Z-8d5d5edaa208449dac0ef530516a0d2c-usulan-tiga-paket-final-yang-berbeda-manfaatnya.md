# Usulan tiga paket final yang berbeda manfaatnya

- Waktu UTC: 2026-11-20T06:12:43.441536+00:00
- Area: pm
- Status: rekomendasi alternatif atas masukan Andika; belum mengunci scope tim
- Branch: memory/pm/final-options-20261120
- Referensi kode: Revisi rekomendasi PR 7; belum keputusan scope tim
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika menilai dua paket final sebelumnya (review usulan dan approval ke Kanban)
terasa kurang berdiri sendiri. Ia meminta dua alternatif task final dan satu tabel
yang menggabungkan fitur inti semifinal serta tiga paket final.
Review manusia dan persistensi tetap diperlukan, tetapi diusulkan menjadi satu paket
AI lengkap. Sumber: [[Coora - Draf Abstrak]], [[PRD]], [[TRD]],
[[Coora - Roadmap Semifinal dan Final]], [[Coora - Survei Mahasiswa]].

| Fase | Fitur/task | Batas penerimaan yang diusulkan |
| --- | --- | --- |
| Semifinal | Login, workspace, undangan | Dua akun masuk/bergabung; nonanggota ditolak |
| Semifinal | Kanban dasar | Buat/edit tugas, pemilik, deadline, tiga status; persisten setelah reload |
| Semifinal | Chat | Dua akun bertukar pesan dan membaca riwayat; reconnect mengambil state terbaru |
| Semifinal | Kalender dan pengingat dasar | Simpan jadwal yang dipilih manual, tampilkan deadline dan pengingat sederhana |
| Semifinal | Voice room | Dua pengguna join, bicara, mute dan leave |
| Semifinal | File Google berizin | Hubungkan dan uji editing Docs/Sheets/Slides di Coora sesuai abstrak |
| Final, kandidat baru A | AI hasil rapat menjadi tindak lanjut | Consent audio, Gemini, ringkasan keputusan/usulan, edit/terima/tolak; hanya yang diterima masuk Kanban, tanpa duplikasi; kuota dan cleanup |
| Final, kandidat baru B | Pencarian jadwal bersama melalui voting | Pengusul memilih beberapa slot, anggota memberi ketersediaan, sistem menampilkan kecocokan, koordinator mengonfirmasi lalu menyimpan jadwal. Tidak ada kecocokan ditampilkan jelas; tidak mengklaim semua setuju dari mayoritas |
| Final, kandidat baru C | Check-in progres anggota dan hambatan | Pemilik tugas menulis progres/hambatan dan kebutuhan bantuan; koordinator melihat tugas terlambat/terhambat per pemilik, menindaklanjuti; hambatan bisa diperbarui/diselesaikan dan tersimpan |

Paket B menambah proses mencapai kesepakatan waktu, berbeda dari sekadar menyimpan
jadwal pada kalender. Tidak memakai optimasi AI atau sinkronisasi kalender eksternal.
Paket C menambah alur check-in dan penyelesaian hambatan, bukan hanya grafik status
Kanban. Aktivitas aplikasi bukan bukti mutu/besar kontribusi; jangan membuat skor
kerajinan atau label anggota malas dari jumlah pesan atau klik.
Keduanya berkaitan dengan temuan eksploratif 24/40 sulit mencari jadwal dan 23/40
sulit memantau anggota pasif/pekerjaan belum selesai, bukan bukti manfaat fitur telah teruji.

Pola alur untuk pertimbangan desain (bukan integrasi produk atau klaim kebaruan):
- Voting jadwal: https://support.microsoft.com/en-us/outlook/scheduling-poll-voting
- Penanda hambatan: https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/

Kandidat A mempertahankan komitmen final abstrak, sedangkan B dan C adalah usulan
perluasan rancangan. Tidak menimpa FD-01–FD-03 lama dalam roadmap atau PRD/TRD.
Tim perlu menyepakati scope setelah menguji kelayakan terhadap durasi Final Day;
paket AI lengkap berpotensi paling berat. Kontrak/desain/tes dapat dipersiapkan,
implementasi substantif yang dinyatakan sebagai pekerjaan Final Day harus benar-benar tersisa.

## Verifikasi

Fetch origin dilakukan sebelum worktree dibuat, basis origin/main 6678c81.
Rekomendasi dibandingkan dengan abstrak, roadmap dan snapshot survei yang tersimpan.
Pola voting jadwal dan penanda hambatan dikonfirmasi melalui dokumentasi primer
Microsoft serta Atlassian. Tidak menjalankan produk, uji pengguna, atau mengestimasi
waktu implementasi berdasarkan benchmark. Validasi Markdown/checksum melalui
python3 tools/check_vault.py dan git diff --check pada PR ini.

## Keterbatasan dan handoff

Menunggu keputusan Andika/tim mengenai tiga paket; rekomendasi ini belum mengubah
scope atau mengizinkan implementasi. Roadmap/PRD/TRD hanya dikonsolidasikan setelah
keputusan tim. Integrasi, izin workspace, zona waktu, retry/deduplikasi dan uji dua akun
harus diperhatikan saat rincian paket disepakati. Tidak memberi jaminan fitur selesai
dalam sesi final yang durasinya belum diverifikasi.
