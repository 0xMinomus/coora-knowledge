# Tanda tangan Hal 13, README sync, kunci [23], dan seluruh P0 ke Pre-Semifinal

- Waktu UTC: 2026-11-29T14:29:19.131748+00:00
- Area: pm
- Status: selesai; audit akses `[23]`, tanda tangan Hal 13, README frontend/backend, dan `6/6` P0 `Backlog_Perbaikan` diterapkan
- Branch: memory/pm/semifinal-polish-p0-20261129
- Referensi kode: coora-frontend@52fd657, coora-backend@23f9033
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Rencana dan Validasi]] · [[Coora - Penilaian Proyek]]

## Konteks dan perubahan

Pada **29 November 2026**, dilakukan penutupan temuan audit kepatuhan proposal, kode/README, dan pembagian fase `Backlog_Perbaikan`:

1. **Penguncian akses `[23]` & penyelarasan teknis proposal (`Coora_Proposal`):**
   - Spreadsheet QA `[23]` (`1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ`) diverifikasi sudah dikunci ke **`anyoneWithLink -> reader`** (tidak lagi `writer`).
   - Warna teks sel `26-29 Nov 2026` pada `Table 3` baris 3 kolom 3 diseragamkan ke hitam (`#000000`).
   - `§5.2` dikoreksi dari `62 endpoints` menjadi **`(81 operations across 61 paths, OpenAPI 0.4.1)`** sesuai isi `coora-backend/api/openapi.yaml`.
   - Tanda tangan Team Leader (`180×62 px` RGBA PNG hasil crop) dipasang di Halaman 13 (`Appendix: Declaration of Originality`) tepat antara `Team Leader,` dan `I Komang Andika Putra` (`260830611107 – Universitas Udayana`).

2. **Sinkronisasi `README.md` frontend & backend sebelum publikasi 30 Nov:**
   - `coora-frontend/README.md` (`52fd657`): mencantumkan bahwa tipe tautan `Keep` dan `Forms` disiapkan di balik flag nonaktif untuk tahap Final Day, memperbarui catatan `vercel.json` (COOP/COEP hanya pada rute tamu landing page), mencatat `Claude Opus 5.5` serta ringkasan optimasi Semifinal (`eb7fa0f`, `cd8d561`, PR #7 `50ad5b4`, PR #8 `f4ff552`, PR #9 `09f3adf`, `10` suite / `101` tes).
   - `coora-backend/README.md` (`23f9033`): memperbarui rentang migrasi SQL dari `000001`–`000007` menjadi `000001`–`000009` (`24` tabel).
   - Commit SHA `[20]` (`52fd657`) dan `[21]` (`23f9033`) disinkronkan pada `§5.2`, `§5.5`, dan `References`.

3. **Seluruh `6/6` item `P0` dipindahkan ke `Pre-Semifinal Freeze (29-30 Nov)`:**
   - Pada `Backlog_Perbaikan` (`[24]`, `1uayOfMc37_R8AMjUISCHCv_kG3CkYfFlu0mCPVlzy2A#gid=512864113`), 3 item `P0` tersisa (`BUG-01`, `LAY-01`, `DRV-01`) dipindahkan ke `Pre-Semifinal Freeze (29-30 Nov)` bersama `PERF-01`, `TSK-01`, dan `UI-01` (sehingga seluruh **`6/6` P0** dan total **`17` item** masuk target pre-Semifinal; `COM-04`, `COM-05`, `COM-07` tetap di `Final Day`).

## Verifikasi

- `gdrive readonly permissions 1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ`: `anyone -> reader`.
- `gsheets readonly read ... Backlog_Perbaikan!A1:I50`: `6/6` item `P0` berada di `Pre-Semifinal Freeze (29-30 Nov)` (total `17` item), dan `Final Day` tetap utuh.
- Audit visual & ekspor PDF (`proposal_p51.pdf` & `p51_page13-13.png`): tepat **`13` halaman**, tanda tangan tampil jelas dan seimbang di Halaman 13, `0` sisa `62 endpoints`, `0` titik koma, `0` sitasi tanpa link.

## Keterbatasan dan handoff

- Masih menunggu edit manual gambar `Team OxAlpha` -> `Team 0xAlpha` di Cover & pill header serta perapihan margin kanan `Art Darrell Ridel Rumagit` pada Cover.
- Sisa item dari `17` target `Pre-Semifinal Freeze (29-30 Nov)` sedang dikerjakan; item yang tidak sempat selesai sebelum cutoff 30 Nov 23:59 WIB wajib dikembalikan ke `7-16 Dec Prep` dan setiap commit baru disinkronkan ulang ke SHA `[20]`/`[21]` sebelum ekspor PDF final dan publikasi 3 repo.
