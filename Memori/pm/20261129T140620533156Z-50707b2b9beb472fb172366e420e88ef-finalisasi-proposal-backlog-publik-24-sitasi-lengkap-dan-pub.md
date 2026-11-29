# Finalisasi proposal, backlog publik [24], sitasi lengkap, dan publikasi repo 30 Nov

- Waktu UTC: 2026-11-29T14:06:20.533156+00:00
- Area: pm
- Status: selesai; `Coora_Proposal` (`1SDmsRv-xoks4QbgyFBGCMUMwo6OEBhYnVZzkXekJtbs`) lulus audit 13 halaman
- Branch: memory/pm/semifinal-proposal-sync-20261129
- Referensi kode: coora-frontend@09f3adf, coora-backend@fa415a8
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Rencana dan Validasi]] · [[Coora - Penilaian Proyek]]

## Konteks dan perubahan

Pada **29 November 2026**, dilakukan penyelarasan akhir `Coora_Proposal`, pemisahan dokumen uji publik `[23]`–`[24]`, penjadwalan fase perbaikan bug sebelum freeze, dan penyiapan visibilitas publik tiga repositori untuk penilaian Semifinal:

1. **Penyelarasan penulisan teknis, metrik `350+`, dan Deklarasi Resmi (§4–§7, Hal 13):**
   - Menerapkan masukan penulisan teknis dari Art Darrell pada `§4.1`–`§4.4`, `§5.2`, `§6.1`, `§6.4`, dan `§7.2` (fokus pada keputusan desain & batasan risiko dibanding daftar spesifikasi berulang).
   - Menyeragamkan seluruh penyebutan akun terdaftar di proposal menjadi `350+` (didukung bukti snapshot agregat database live pada folder `[25]`).
   - Memasang teks verbatim resmi **Declaration of Originality** STACK 2026 pada Halaman 13 (`Badung, 29 November 2026`, `I Komang Andika Putra`, `260830611107 – Universitas Udayana`).

2. **Spreadsheet publik termasking PII `[24]` (`Backlog_Perbaikan`) & pembersihan `[23]`:**
   - Memisahkan log uji publik menjadi spreadsheet publik berizin `anyoneWithLink -> reader` (`1uayOfMc37_R8AMjUISCHCv_kG3CkYfFlu0mCPVlzy2A`) dengan dua tab: `Form Responses 1` (`202` baris mentah -> `200` responden valid, seluruh kolom kontak/bukti termasking dari PII) dan `Backlog_Perbaikan` (`49` item deduplikasi terstruktur).
   - Menambahkan fase **`Pre-Semifinal Freeze (29-30 Nov)`** pada `Backlog_Perbaikan` mencakup `3` item yang sudah `Fixed`/`Improved` dari `coora-frontend` PR #7 (`50ad5b4`), PR #8 (`f4ff552`), dan PR #9 (`09f3adf`) (`PERF-01`, `PERF-02`, `PERF-03`) serta `11` kandidat quick-win `Open` (`UI-01`, `TSK-01`, `LAY-03`, `LAY-07`, `DRV-02`, `DRV-03`, `TSK-03`, `TSK-05`, `CAL-01`, `CAL-02`, `COM-01`). Tiga item substantif Final Day (`COM-04`, `COM-05`, `COM-07`) tetap dijaga di `Final Day`.
   - Membersihkan spreadsheet QA `[23]` (`1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ`) agar hanya memuat tab `QA_2User_Matrix` (10 skenario uji dua pengguna).

3. **Sinkronisasi SHA, sitasi lengkap ber-link, dan status repo publik 30 Nov:**
   - Menarik `coora-frontend@09f3adf` dan `coora-knowledge@b7fa853`, lalu menyinkronkan SHA dan cakupan uji frontend (`10 test suites`, `87 unit and 14 widget tests`) ke `§5.2`, `§5.5`, `§6.1`, `Table 4`, dan `References [20]–[22]`.
   - Menambahkan sitasi ber-link ke seluruh klaim & tabel yang sebelumnya belum bersitasi (`§2.4`, `§3.2`, `§3.3`, `§5.1 Table 3`, `§5.4`, `§6.3 Table 4`, dan `§7.1`), serta menautkan `[24]` pada `§6.1` dan `Table 3 Row 5` langsung ke tab `#gid=512864113` (`Backlog_Perbaikan`).
   - Memperbarui `§5.5` dan `References [20]–[22]` sesuai keputusan Andika bahwa ketiga repositori (`coora-frontend`, `coora-backend`, `coora-knowledge`) akan dibuka publik pada **30 November 2026** untuk proses review Semifinal.

## Verifikasi

- Audit JSON & ekspor PDF (`proposal_p49.pdf`) via `gdocs readonly read`, `gdocs readonly export`, `pdfinfo`, dan `pdftotext`:
  - Total halaman: **`13`** (`A4`, Halaman 1 = Cover, Halaman 2–11 = 10 halaman isi bernomor `1`–`10`, Halaman 12 = `References`, Halaman 13 = `Appendix: Declaration of Originality`).
  - Sitasi: `25/25` referensi terpakai; **`0`** sitasi tanpa hyperlink sebelum `References`; deep-link `#gid=512864113` aktif di `Table 3 Row 5` dan `§6.1`.
  - Gaya & teks: `0` titik koma (`;`), `0` teks `<11 pt`, `0` font non-`Google Sans`, `0` override warna polos `#010101`.
- Verifikasi spreadsheet `[24]`: `Backlog_Perbaikan!A1:I50` terbaca `49` item (`14` bertarget `Pre-Semifinal Freeze (29-30 Nov)`, validasi dropdown Kolom F & lebar `225 px` aktif); seluruh `Final Day` tetap `Open`.

## Keterbatasan dan handoff

- Penyuntingan manual Google Docs masih diperlukan Andika sebelum ekspor final: ubah `Team OxAlpha` -> `Team 0xAlpha` pada Cover & pill header, perbaiki margin kanan nama `Art Darrell Ridel Rumagit` pada Cover, seragamkan warna teks hitam pada sel `26-29 Nov 2026` di `Table 3`, dan tempel tanda tangan di Halaman 13.
- Item dari `11` kandidat quick-win `Pre-Semifinal Freeze` di `Backlog_Perbaikan` yang tidak sempat selesai/merged sebelum cutoff 30 Nov 23:59 WIB harus dikembalikan ke `7-16 Dec Prep` (dan bila ada fix baru yang di-merge, sinkronkan ulang SHA `[20]`/`[21]` ke proposal).
- Sebelum mengubah visibilitas ketiga repo GitHub ke **Public** pada 30 Nov, lakukan pemindaian cepat riwayat git terhadap rahasia, kredensial VM, atau tautan privat, lalu uji akses Incognito seluruh tautan `[18]`–`[25]`, dan selesaikan video demo (`<= 2 menit`, `>= 1080p`, landscape `16:9`, bahasa Inggris).
