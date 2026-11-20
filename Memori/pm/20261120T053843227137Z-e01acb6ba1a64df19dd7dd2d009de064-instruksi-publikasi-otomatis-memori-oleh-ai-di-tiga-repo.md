# Instruksi publikasi otomatis memori oleh AI di tiga repo

- Waktu UTC: 2026-11-20T05:38:43.227137+00:00
- Area: pm
- Status: perubahan diizinkan Andika; PR frontend/backend merged, vault mengikuti status PR ini
- Branch: memory/pm/auto-publish-20261120
- Referensi kode: https://github.com/0xMinomus/coora-frontend/pull/1 dan https://github.com/0xMinomus/coora-backend/pull/1
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika pada 20 November 2026 meminta: “Bisa ga AGENTS.md masing masing dan obsidian
ada instruksi otomatis push commit memory obsidian”. Permintaan tersebut menjadi izin
spesifik untuk menambahkan alur publikasi memori pada ketiga AGENTS.md.
Larangan perubahan instruksi tanpa izin Andika tetap dipertahankan.

Setelah pekerjaan bermakna, AI diwajibkan membuat catatan unik pada worktree/branch
knowledge sesi sendiri, memeriksa diff, menjalankan validasi, commit path sendiri,
fetch/sinkronisasi, push branch, membuat/menggunakan PR, menunggu check dan merge
normal untuk catatan rutin bila semua syarat terpenuhi. Gunakan head SHA teruji dan
verifikasi MERGED serta merge commit tersedia pada origin/main.
Tidak perlu menunggu permintaan commit/push lagi untuk catatan rutin yang telah diizinkan.
[[Coora - Protokol Memori Bersama]] diperjelas dengan prasyarat dan contoh kelanjutan PR.

Instruksi tidak mengizinkan push kode produk di luar konteks tugas, auto-merge
PRD/TRD/scope/AGENTS/dokumen inti, melewati proteksi, --admin, force-push, overwrite
atau reset perubahan lain. Jika jaringan/auth/CI/review/konflik menghalangi, AI wajib
melaporkan status lokal/pushed/pending dan lokasi nyata, bukan mengklaim sukses.
Ini perilaku AI selama tugas; bukan daemon yang mengunggah semua edit manual Obsidian.
[[Coora - Auto Sync Vault]] tetap mengambil main saja.

## Verifikasi

git diff --check lulus pada tiga worktree. Checksum kedua PDF sumber pada frontend
serta backend cocok; tools/check_vault.py lulus pada worktree vault.
Bagian baru AGENTS di tiga repo identik dan aturan lama tetap dipertahankan.
Tidak mengubah kode produk, tool auto_sync.py, CODEOWNERS atau branch protection.
Tidak membuat tes baru untuk perubahan instruksi Markdown ini.

Frontend PR #1 merged normal menjadi fc969ceae045bf9903fbb6f2db84d46e304c1426;
backend PR #1 merged normal menjadi 6b215d17d3896bd7e8d4654a85e7447675093de0.
Keduanya menggunakan --match-head-commit dan tanpa --admin.
Vault: hasil pemeriksaan wajib dan status merge dapat dilihat pada PR yang memuat catatan ini.
Referensi resmi perilaku instruksi: https://learn.chatgpt.com/docs/agent-configuration/agents-md
Tidak menguji kepatuhan agen lain atau akses di laptop anggota.

## Keterbatasan dan handoff

Anggra dan Art perlu mengambil AGENTS terbaru pada repo kode masing-masing sekali
melalui pull --ff-only dari main yang bersih; auto-sync knowledge tidak mengunduh repo kode.
AI sesi aktif harus membaca ulang instruksi; sesi baru menggunakan instruksi yang terbaru.
Git/Python/gh yang login atau konektor setara dan akses knowledge diperlukan.
Runtime/sandbox bisa tetap memerlukan persetujuan atau menolak network; AGENTS tidak
mengubah kebijakan environment. Undangan collaborator harus diterima masing-masing akun.
Agen lain tetap harus membaca ulang vault setelah pembaruan disk dan tidak otomatis
berbagi chat/context aktif.
