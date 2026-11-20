# AI final disetujui dan kandidat tambahan di luar fitur inti

- Waktu UTC: 2026-11-20T06:19:46.205149+00:00
- Area: pm
- Status: koreksi scope oleh Andika; dua fitur tambahan masih rekomendasi
- Branch: memory/pm/noncore-final-20261120
- Referensi kode: Tindak lanjut PR 8 dan PR 9; pemilihan fitur tambahan belum final
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika menyatakan Final 1 oke. Paket AI audio → ringkasan/usulan → review/edit →
approval ke Kanban diterima sebagai satu paket final. Ia menegaskan pengingat otomatis
serta pemantauan progres/hambatan adalah fitur inti dan harus masuk semifinal.
Ia meminta dua task tambahan yang bukan fitur inti untuk kandidat Final 2 dan Final 3.

Koreksi ini menggantikan usulan menunda pengingat/check-in pada catatan PR 8 dan PR 9.
Jangan sengaja menahan fitur inti itu untuk memenuhi jumlah pekerjaan Final Day.
Voting tetap tidak dipilih. Tiga task final belum lengkap disepakati karena kandidat baru
kedua/ketiga di bawah belum dipilih pengguna.

Rekomendasi dua fitur tambahan di luar komitmen inti [[Coora - Draf Abstrak]]:

| Paket | Scope | Bukti penerimaan yang diusulkan |
| --- | --- | --- |
| Final 1 diterima | AI hasil rapat jadi tindak lanjut | Consent, audio Gemini, ringkasan/usulan, review/edit/terima/tolak; tugas disetujui tersimpan tanpa duplikasi; kuota dan cleanup |
| Final 2 kandidat | Template proyek kuliah yang dapat dipakai ulang | Pengguna membuat/menyimpan template berisi struktur dan daftar tugas contoh, memilih tanggal mulai, preview tugas/deadline relatif, lalu membuat workspace baru. Hasil persisten dan terisolasi dari sumber; retry tidak menggandakan workspace |
| Final 3 kandidat | Ekspor laporan proyek untuk dosen/arsip kelompok | Pengguna berizin memilih periode/isi, preview rekap tugas, pemilik, status, deadline dan link hasil kerja, lalu mengunduh PDF serta CSV. Isi sesuai data aktual dan terbatasi workspace; laporan tidak bergantung pada keberhasilan AI |

Template membantu memulai tugas berulang seperti makalah, presentasi, praktikum tanpa
membuat ulang struktur. Tidak menyalin chat, anggota, token, OAuth, atau file Google
private; template hanya konfigurasi/tugas contoh, bukan duplikasi seluruh data workspace.
Preview deadline relatif dan penerapan template ke data persisten menjadikannya alur
tersendiri, bukan hanya pilihan tampilan. Mulai dari template terstruktur, tanpa marketplace.

Laporan membantu menyiapkan rekap untuk dosen atau arsip kelompok. Tautan file Google
pada laporan tetap mengikuti izin sumber; tidak otomatis menyalin isi dokumen atau
membuatnya publik. Pemilik/status tugas dan log aplikasi bukan bukti kualitas kontribusi;
jangan menilai mahasiswa otomatis. Fitur export tidak boleh mengubah tugas asli.

Kedua nilai guna tersebut adalah hipotesis desain tambahan, belum didukung uji
permintaan/efektivitas pada survei n=40. Keduanya tidak disebut sebagai fitur eksplisit
abstrak, tidak menjadi persyaratan core, dan dapat dibangun relatif terpisah dari paket AI.
Tiap paket mencakup UI, model/API, persistensi/otorisasi dan validasi hasil sehingga
perlu dievaluasi beban kerjanya berdasarkan durasi build resmi yang belum diverifikasi.

Referensi primer pola umum, bukan integrasi atau klaim kebaruan:
https://www.notion.com/help/database-templates
https://support.atlassian.com/jira/kb/how-to-export-issues-from-jira-cloud-in-csv-format

Acuan: [[PRD]], [[TRD]], [[Coora - Roadmap Semifinal dan Final]].
Roadmap/PRD/TRD belum dikonsolidasikan karena pengguna masih memilih dua tambahan;
catatan sesi ini menjelaskan koreksi terbaru dan tidak memulai implementasi.

## Verifikasi

Fetch origin sebelum worktree dibuat, basis d73deee. Abstrak, roadmap, protokol dan
catatan pengganti voting dibaca ulang. Tidak menguji produk, memilih library,
menetapkan waktu implementasi, atau mengubah AGENTS/PDF/dokumen inti.
Validasi catatan: tools/check_vault.py dan git diff --check pada PR sesi ini.

## Keterbatasan dan handoff

Pengingat dan pemantauan progres tetap pada semifinal berdasarkan koreksi Andika.
Paket AI final diterima, sementara template dan ekspor laporan memerlukan pemilihan
pengguna sebelum dikunci sebagai dua task final. Persiapkan kontrak/desain/tes tanpa
menyelesaikan implementasi substantif yang disisakan untuk Final Day.
Setelah pilihan lengkap, konsolidasi roadmap dan PRD/TRD melalui PR khusus terkoordinasi.
