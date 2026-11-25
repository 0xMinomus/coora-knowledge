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

## Publikasi langsung ke main oleh AI — diperbarui 25 November 2026

Berdasarkan izin Andika pada 20 November 2026 dan pembaruan alur pada **25 November 2026**, **AI tidak perlu membuat Pull Request (PR)** untuk catatan memori rutin maupun pekerjaan kode di `coora-frontend`/`coora-backend`. Setelah validasi lokal lulus, langsung sinkronkan dan **push langsung ke `main`**.

Prasyarat per laptop/environment: Git, Python, hak baca/tulis ke tiga repository (`coora-knowledge`, `coora-frontend`, `coora-backend`).
Kebijakan akses/sandbox environment AI tetap berlaku; AGENTS tidak melewatinya.
Bila prasyarat gagal, laporkan apa yang sudah lokal/terhambat beserta path/commitnya.

Sebelum commit, periksa `git diff` dan `git diff --cached` agar tidak menyertakan perubahan lain.
Commit hanya file milik sesi, fetch, sinkronkan dengan `origin/main` (`git rebase origin/main`), validasi ulang jika perlu, lalu **push langsung ke `main`**.
Jangan force-push, reset/stash pekerjaan orang lain, atau menyelesaikan konflik makna dengan overwrite.
Jika push ditolak karena ada commit baru di `origin/main`, jalankan `git fetch origin && git rebase origin/main` (atau `git pull --rebase origin main`), jalankan `tools/check_vault.py` lagi, lalu push ke `main`.
Verifikasi commit sudah tersedia pada `origin/main` sebelum menyebut catatan telah masuk sumber bersama. Jangan menunggu `auto_sync.py` untuk mengunggah: skrip tersebut hanya mengunduh perubahan `main`.

## Sinkronisasi dan push langsung ke main

~~~sh
python3 tools/check_vault.py
git add Memori/frontend/NAMA-FILE-YANG-DIBUAT.md
git commit -m "docs: catat handoff frontend"
git fetch origin
git rebase origin/main
git push origin HEAD:main
~~~

*(Atau bila bekerja langsung di `main` pada `coora-frontend`/`coora-backend`, jalankan `git pull --rebase origin main` lalu `git push origin main`.)*
Stage hanya file tugas sendiri. Jangan menggunakan `git add .` pada working tree campuran.
Jika rebase konflik pada dokumen bersama, berhenti dan koordinasikan perbedaan makna.
Jangan force-push atau menimpa versi remote untuk "memperbaiki" konflik.

Tidak menutup tugas dengan janji akan commit nanti. Jika seluruh langkah berhasil, sertakan path file dan commit SHA di `main`; bila terhalang, jelaskan kemajuan terakhir dengan jujur.
Tidak perlu membuat commit kosong jika tidak ada informasi baru.

Git menjaga riwayat dan menolak push non-fast-forward. Nama unik menghindari tabrakan path, bukan konflik keputusan. Konsolidasi dokumen inti dilakukan satu penanggung jawab pada satu waktu setelah membaca catatan kedua area.
Jika izin/jaringan gagal, simpan lokal dan laporkan path/commit serta status belum tersinkron.
Jangan mengklaim seluruh tim sudah menerima konteks.

## AGENTS.md dan sumber PDF

AGENTS.md tidak boleh diubah tanpa izin eksplisit Andika. Catat izin pada PR bila diubah.
Tidak boleh menghapus guard atau membuat override untuk melemahkan aturan tersebut.
PDF referensi adalah snapshot read-only; update versi sumber memerlukan instruksi pengguna,
checksum baru dan sinkronisasi salinan ketiga repo.
