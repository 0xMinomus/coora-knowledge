# Coora — Status Repository

Diverifikasi 19 November 2026 lewat GitHub API dan Git push.

| Repo | URL | Visibility | Branch |
| --- | --- | --- | --- |
| Frontend | https://github.com/0xMinomus/coora-frontend | PRIVATE | main |
| Backend | https://github.com/0xMinomus/coora-backend | PRIVATE | main |
| Vault | https://github.com/0xMinomus/coora-knowledge | PRIVATE | main |

Ketiga repo sudah dibuat dan initial contents telah di-push.
Akses anggota belum diundang karena Andika memilih mengaturnya sendiri nanti.
Repo frontend/backend berisi instruksi, README dan PDF; belum berisi kode produk.
Vault berisi PRD v0.3, TRD v0.1, roadmap, memori aktif dan arsip lama.

## Proteksi yang aktif

Diperbarui **25 November 2026** atas instruksi Andika:
- Pada ketiga repository (`coora-frontend`, `coora-backend`, `coora-knowledge`), persyaratan **Pull Request (`required_pull_request_reviews`) dan required status checks pada `main` telah dilepas** agar anggota tim dan AI dapat melakukan `git push` langsung ke `main` tanpa harus membuat PR terlebih dahulu.
- **Force-push (`allow_force_pushes=false`) dan penghapusan branch `main` (`allow_deletions=false`) tetap dilarang.**
- `CODEOWNERS` tetap mencatat kepemilikan `AGENTS.md`, dan aturan AI tetap mewajibkan izin eksplisit Andika sebelum mengubah `AGENTS.md`.
- Pemeriksaan CI GitHub Actions pada `coora-knowledge` tetap berjalan otomatis pada setiap `push` ke `main`; AI wajib menjalankan `tools/check_vault.py` secara lokal sebelum push.

## Verifikasi

- Kedua PDF sumber disalin byte-identik ke tiga repo dan checksum diperiksa.
- Tautan dokumen aktif dan penanda konflik diperiksa tools/check_vault.py.
- Uji Git lokal: 16 catatan frontend/backend dibuat bersamaan tanpa tabrakan nama;
  seluruhnya bertahan sesudah sinkronisasi. Push tertinggal ditolak, rebase catatan
  berbeda berhasil, perubahan bertentangan pada PRD berhenti sebagai konflik.
- CI GitHub PR #1 lulus, termasuk pemeriksaan vault dan uji memori concurrent.
  PR finalisasi sudah di-merge melalui aturan normal. Catatan handoff ada di Memori/pm.
  GitHub Checks menjadi sumber status pemeriksaan setiap commit selanjutnya.
- Scan sederhana tidak menemukan pola kredensial di berkas yang dipublikasikan.
  Data mentah survei dan konfigurasi pribadi Obsidian tidak dimasukkan Git.

## Lokasi lokal

Checkout git aktif untuk tim berada di coora-workspace/coora-knowledge,
berdampingan dengan coora-frontend dan coora-backend.
Buka checkout knowledge tersebut sebagai vault Obsidian untuk build berikutnya.
Folder vault awal di luar coora-workspace sudah diperbarui pada migrasi ini tetapi
menjadi snapshot transisi; jangan memperbarui dua salinan sebagai sumber terpisah.
Sumber bersama berikutnya adalah repository coora-knowledge.

[[Coora - Environment Build dan Kolaborasi]] · [[Coora - Protokol Memori Bersama]].
