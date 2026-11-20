# Akses kedua collaborator aktif dan alur push tanpa approval PM

- Waktu UTC: 2026-11-20T07:05:59.873947+00:00
- Area: pm
- Status: diverifikasi aktif; tidak ada perubahan izin/proteksi pada sesi ini
- Branch: memory/pm/access-active-20261120
- Referensi kode: GitHub REST collaborators, invitations dan branch protection, 20 November 2026
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika menanyakan cara teman melakukan commit/push tanpa izinnya.
Pemeriksaan GitHub API pada coora-frontend, coora-backend dan coora-knowledge
menunjukkan adrr-dev dan NeffexRa sudah menjadi collaborators dengan role_name=write,
permissions.push=true, permissions.pull=true dan admin=false.
Daftar invitations kosong pada ketiga repo. Status pending pada catatan undangan
sebelumnya sudah tidak berlaku; kedua akun telah menerima akses.

Main di ketiga repo tetap dilindungi melalui PR, required_approving_review_count=0,
require_code_owner_reviews=true. Vault mewajibkan check validate dan up-to-date.
Perubahan rutin di luar file milik CODEOWNERS dapat di-commit/push pada branch sendiri,
lalu dibuat dan di-merge melalui PR normal tanpa menunggu approval Andika,
selama tidak ada konflik, review penghambat atau check wajib belum lulus.
Perubahan AGENTS/CODEOWNERS tetap mengikuti izin eksplisit/review owner.
Tidak mengubah proteksi, mem-bypass, mengundang ulang atau mencoba push ke main.

Commit berlangsung lokal; akses write diperlukan untuk push branch ke repo bersama.
Pada kode gunakan branch fitur sendiri, stage file eksplisit, commit, push -u origin HEAD,
buat PR lalu merge normal. Untuk vault gunakan worktree dan memory/<area>/<id-unik>
serta [[Coora - Protokol Memori Bersama]], bukan menulis clone main yang disinkronkan.
AI sudah diinstruksikan memublikasikan catatan rutin; tetap perlu GitHub CLI/konektor
login serta hak akses environment. Persetujuan command pada aplikasi AI terpisah
dari approval PR GitHub dan tidak diubah oleh pemberian akses repository.

Acuan: [[Coora - Status Repository]], [[Coora - Memori Proyek]], [[PRD]], [[TRD]].
Sumber aturan PR: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

## Verifikasi

GET collaborators: kedua username dengan role write/push=true pada masing-masing
repo; GET invitations: [] pada ketiga repo; GET branches/main/protection:
PR review count=0, codeowner review=true, vault check validate strict=true.
Pemeriksaan dilakukan dengan akun pemilik, bukan login sebagai anggota.
Tidak menjalankan push uji memakai identitas teman atau menguji runtime laptop mereka.
Validasi catatan melalui tools/check_vault.py dan git diff --check pada PR ini.

## Keterbatasan dan handoff

Anggota login memakai akun GitHub yang sudah menerima akses. PR rutin bisa mereka
merge sendiri setelah check lulus; bila ditolak, periksa pesan izin/konflik/check/review
aktual, jangan melemahkan proteksi. Tidak ada kebutuhan menunggu Andika untuk perubahan
rutin yang tidak menyentuh berkas terlindungi.
