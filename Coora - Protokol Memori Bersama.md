# Coora — Protokol Memori Bersama

Berlaku untuk frontend, backend, QA dan PM. [[AGENTS]] · [[Coora - Indeks Memori]].
Tujuan: satu sumber konteks, perubahan dapat ditelusuri, dan mengurangi bentrok.
Ini bukan jaminan bahwa dua AI selalu mengambil keputusan sama.

## Sebelum bekerja

1. Pastikan tiga repo tersedia dan akses vault diizinkan oleh environment AI.
2. Pada clone knowledge yang bersih, fetch origin dan perbarui main dengan fast-forward.
   Jangan stash/reset perubahan orang lain secara otomatis.
3. Setiap agen/sesi penulis memakai **worktree dan branch sendiri**, termasuk dua agen
   yang berjalan di laptop sama. Jangan berpindah branch pada working tree milik sesi lain.
4. Nama branch: memory/<area>/<id-unik>. Area frontend/backend/qa/pm.

Contoh dari root clone knowledge (ganti id-contoh dengan id sesi unik):

~~~sh
git fetch origin
git worktree add ../coora-memory-frontend-id-contoh -b memory/frontend/id-contoh origin/main
cd ../coora-memory-frontend-id-contoh
python3 tools/new_memory.py --area frontend --title "Handoff integrasi board" --code-ref "URL-PR-atau-SHA"
~~~

Catat path worktree terpilih di konteks tugas. Baca dokumen dan tulis catatan di worktree itu.
PRD/TRD dan dokumen main yang sudah merge tetap acuan; usulan belum merge dilabeli pending.
Jika ada PR penting yang belum merge, koordinasikan tim agar tidak menganggapnya keputusan final.

## Penulisan rutin

- tools/new_memory.py membuat file baru secara eksklusif dengan UTC + UUID + area;
  tidak melakukan commit/push atau menimpa file.
- Tulis keputusan, hasil uji, keterbatasan, dan handoff di catatan baru milik sesi.
- Boleh membuat MD domain baru di branch terpisah; gunakan nama jelas, tautan WikiLink,
  sumber dan status. Periksa apakah topik sudah ada sebelum menduplikasi.
- Jangan menambah entri serentak pada satu log/index/tabel pusat.
  Indeks memori menggunakan pencarian folder; catatan menghubungkan PRD/TRD dengan WikiLink.
- Jangan mengedit catatan sesi orang lain. Koreksi lewat catatan baru yang menautkan sumber,
  atau koordinasikan perubahan bila sumbernya benar-benar keliru.
- Perubahan PRD/TRD/keputusan lintas domain dibuat dalam PR khusus dan dikoordinasikan
  dengan penanggung jawab, bukan otomatis diringkas oleh dua AI sekaligus.

## Publikasi rutin oleh AI — tanpa menunggu permintaan commit/push

Berdasarkan izin Andika pada 20 November 2026, pekerjaan bermakna belum ditutup
sebelum AI mencoba memublikasikan memori sesi: catatan unik → validasi → commit →
push branch → PR → pemeriksaan → merge normal bila seluruh syarat terpenuhi.
Tidak perlu meminta persetujuan tambahan untuk langkah rutin tersebut.
Izin ini mencakup catatan sesi sendiri, bukan otomatisasi push kode FE/BE atau
konsolidasi PRD/TRD, instruksi, PDF, keputusan lintas domain maupun catatan orang lain.

Prasyarat per laptop/environment: Git, Python, hak baca/tulis knowledge dan gh auth login
(atau konektor setara) dengan hak membuat serta menggabungkan PR.
Selesaikan login GitHub saat setup; jangan menyimpan token pada vault.
Kebijakan akses/sandbox environment AI tetap berlaku; AGENTS tidak melewatinya.
Bila prasyarat gagal, laporkan apa yang sudah lokal/pushed/pending beserta path/branch/PR.

Sebelum commit, periksa git diff dan git diff --cached agar tidak menyertakan perubahan lain.
Commit hanya file milik sesi, fetch, sinkronkan dengan origin/main, lalu push branch sendiri.
Rebase hanya sebelum branch dipublikasikan. Setelah push, gunakan merge origin/main
bila perlu, validasi ulang, commit hasil merge dan push biasa; jangan force-push.
Konflik makna atau perubahan inti memerlukan koordinasi, bukan penyelesaian otomatis.
Jika base berubah berulang, laporkan PR pending; jangan melakukan retry tanpa batas.

Gunakan kembali PR untuk branch yang sama. Setelah semua check wajib pada head terakhir
berhasil, periksa bahwa diff hanya catatan rutin sendiri, tidak ada konflik, review wajib
tertunda atau keputusan yang belum disepakati. Ambil SHA terbaru dan merge normal dengan
--match-head-commit agar tidak menggabungkan head lain yang belum diperiksa.
Jangan memakai --admin, direct push main atau mengubah proteksi untuk menyelesaikan alur.
Jika review diperlukan atau merge ditolak, biarkan PR pending dan laporkan alasannya.
Verifikasi state MERGED dan commit merge tersedia pada origin/main sebelum menyebut
catatan telah masuk sumber bersama. Jangan menunggu auto_sync.py untuk mengunggah:
skrip tersebut hanya mengunduh perubahan main, dan bukan pengganti commit/PR oleh AI.

## Sinkronisasi dan merge

~~~sh
python3 tools/check_vault.py
git add Memori/frontend/NAMA-FILE-YANG-DIBUAT.md
git commit -m "docs: catat handoff frontend"
git fetch origin
git rebase origin/main
git push -u origin HEAD
gh pr create --base main --title "Memori frontend: handoff board" --body-file /tmp/coora-pr.md
~~~

Siapkan body PR yang nyata sebelum perintah terakhir. Stage hanya file tugas sendiri.
Jangan menggunakan git add . pada working tree campuran.
Frontend/backend/QA boleh merge perubahan rutin tanpa approval PM, sesuai akses.
Re-fetch/rebase sebelum merge bila base berubah; jalankan pemeriksaan lagi jika isi berubah.
Jika rebase konflik pada dokumen bersama, berhenti dan koordinasikan perbedaan makna.
Jangan force-push atau menimpa versi remote untuk “memperbaiki” konflik.
Bila branch sudah ter-push, update tanpa force dengan merge origin/main atau branch baru
sesuai koordinasi. Jangan menerapkan rebase yang lalu membutuhkan force-push.

Contoh kelanjutan dari PR yang sudah dibuat (jalankan di worktree knowledge).
Ganti nomor dan SHA dengan nilai aktual; tulis body PR di file sementara lokal
sesuai OS dengan --body-file. Pada Windows gunakan py -3 sebagai pengganti python3.

~~~sh
gh pr checks NOMOR_PR --watch
git fetch origin
# Periksa perubahan base, diff PR, review wajib dan SHA head terbaru terlebih dahulu.
gh pr view NOMOR_PR --json headRefOid,reviewDecision,mergeStateStatus
gh pr merge NOMOR_PR --squash --match-head-commit SHA_TERUJI
gh pr view NOMOR_PR --json state,mergeCommit,url
git fetch origin
# Verifikasi mergeCommit merupakan ancestor origin/main sebelum melaporkan merged.
~~~

Tidak menutup tugas dengan janji akan commit nanti. Jika seluruh langkah berhasil,
sertakan URL PR dan status merged; bila terhalang, jelaskan kemajuan terakhir dengan jujur.
Tidak perlu membuat commit kosong jika tidak ada informasi baru.

Git menjaga riwayat dan menolak push non-fast-forward. Nama unik menghindari tabrakan
path, bukan konflik keputusan. Konsolidasi dokumen inti dilakukan satu penanggung jawab
pada satu waktu setelah membaca catatan kedua area.
Jika izin/jaringan gagal, simpan lokal dan laporkan branch/path/PR serta status belum tersinkron.
Jangan mengklaim seluruh tim sudah menerima konteks.

## AGENTS.md dan sumber PDF

AGENTS.md tidak boleh diubah tanpa izin eksplisit Andika. Catat izin pada PR bila diubah.
Tidak boleh menghapus guard atau membuat override untuk melemahkan aturan tersebut.
PDF referensi adalah snapshot read-only; update versi sumber memerlukan instruksi pengguna,
checksum baru dan sinkronisasi salinan ketiga repo.
