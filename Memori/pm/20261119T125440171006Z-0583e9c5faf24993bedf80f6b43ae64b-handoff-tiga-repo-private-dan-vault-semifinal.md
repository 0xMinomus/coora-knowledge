# Handoff tiga repo private dan vault semifinal

- Waktu UTC: 2026-11-19T12:54:40.171006+00:00
- Area: pm
- Status: selesai; bootstrap atas instruksi eksplisit Andika
- Branch: memory/pm/bootstrap-handoff
- Referensi kode: https://github.com/0xMinomus/coora-knowledge/pull/1
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Ketiga repo 0xMinomus/coora-frontend, coora-backend dan coora-knowledge sudah dibuat,
berisi initial commits, dan GitHub API mengonfirmasi PRIVATE dengan default branch main.
Akses anggota akan diatur Andika sendiri, sesuai jawabannya; tidak mengirim undangan.

PRD v0.3, TRD v0.1, roadmap semifinal sampai final, transkripsi PDF final,
status survei n=40, risiko dan sumber acuan sudah diselaraskan.
Snapshot catatan lama disimpan di Arsip. PDF abstrak dan handbook byte-identik
tersimpan pada references di masing-masing repo.
Frontend/backend berisi AGENTS.md yang wajib baca/update vault dan tidak boleh diubah
 tanpa izin eksplisit Andika. Markdown baru diperbolehkan dan harus saling terhubung.
AGENTS.md/CODEOWNERS dilindungi code-owner review; PR rutin tanpa perubahan file milik owner
memiliki required approval count 0. Owner/admin tetap memiliki bypass administratif.

## Verifikasi

- GitHub API mengonfirmasi ketiga repository PRIVATE dan branch protection aktif.
- Tautan aktif, checksum kedua PDF dan penanda konflik lulus pemeriksaan.
- 16 catatan dari dua area dibuat secara concurrent dalam uji lokal, seluruhnya bertahan
  setelah sinkronisasi; stale push ditolak; konflik dokumen yang sama berhenti untuk dibahas.
- Uji yang sama dan validasi vault lulus pada GitHub Actions PR #1.
- PR #1 di-merge melalui aturan normal, tanpa bypass; merge commit 2fc706f.
- Tidak ada kode produk atau integrasi aplikasi yang dibangun/dinyatakan teruji oleh bootstrap ini.

## Keterbatasan dan handoff

Buka coora-knowledge sebagai vault untuk build berikutnya. Folder vault awal adalah
snapshot transisi, bukan sumber edit paralel. Setiap agen penulis memakai worktree/branch
knowledge sendiri, catatan unik per area dan PR; jangan overwrite dokumen inti serentak.
Nama unik tidak menghilangkan konflik keputusan. Lihat [[Coora - Protokol Memori Bersama]].

Langkah tim berikutnya: Andika memberi akses repo, Anggra/Art mengunci toolchain,
auth, library dan kontrak; Abi menyusun acceptance; lalu integrasikan satu core flow.
Kandidat FD-01–FD-03 belum menjadi daftar final tim. Jadwal kompetisi mengikuti salinan
handbook dan perlu dicek kembali terhadap pengumuman panitia.

Terkait: [[Coora - Status Repository]] · [[Coora - Sumber Acuan]] ·
[[Coora - Roadmap Semifinal dan Final]] · [[PRD]] · [[TRD]].
