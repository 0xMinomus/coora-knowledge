# Cut-off public test n=200, migrasi api.coora.tech, dan 19 bukti Drive

- Waktu UTC: 2026-11-28T16:56:07.081786+00:00
- Area: pm
- Status: keputusan dan hasil verifikasi Semifinal diterapkan pada `Coora_Proposal` (snapshot 28–29 Nov 2026)
- Branch: memory/pm/semifinal-n200-api-20261129
- Referensi kode: coora-frontend@747cf7f, coora-backend@fa415a8
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Rencana dan Validasi]] · [[Coora - Penilaian Proyek]]

## Konteks dan perubahan

Pada **28–29 November 2026**, dilakukan tindak lanjut hasil *blind review* juri pada `Coora_Proposal` (`1SDmsRv-xoks4QbgyFBGCMUMwo6OEBhYnVZzkXekJtbs`), cutover host produksi API ke `https://api.coora.tech`, pengarsipan 19 bukti visual & database ke Google Drive `[25]`, serta cut-off data uji kegunaan publik hingga **`n=200`** responden valid:

1. **Audit P0/P1, 3 referensi peer-reviewed baru, dan perapihan Google Docs:**
   - Ditambahkan 3 sitasi Crossref-terverifikasi periode 2023–2026 (`[4]` Lee et al. 2023 *Education Sciences*, `[5]` Didkivska & Vakaliuk 2026 *Discover Education*, `[6]` de la Mora Velasco et al. 2023 *Psychology of Music*), serta pemetaan ulang `[7]`–`[25]`.
   - Perbaikan P0 & P1 pada `Coora_Proposal`: koreksi tanggal `Integration & QA` pada Table 3, penegasan `Voice rooms currently do not record audio` (§6.4), klarifikasi penyimpanan voice notes/attachments chat sebagai `BYTEA` PostgreSQL berkuota per workspace, pencantuman batas kuota AI Final Day gratis `60 min/user/day` melalui kredit API Google tim dengan opsi top-up sukarela pasca-lomba, penghapusan kalimat hitungan commit `"29 of 33 frontend commits"` di §7.2 (pengungkapan alat AI tetap transparan beserta keputusan desain manusia), sinkronisasi outline 37 heading (`Tab dokumen` -> `Coora Proposal`), serta penyeragaman warna teks `NORMAL_TEXT`.

2. **Cutover produksi `https://api.coora.tech` & sinkronisasi 3 repo:**
   - Seluruh repo ditarik (`git pull --ff-only`): `coora-frontend` (`747cf7f`, ubah `apiBase` & tes integrasi ke `https://api.coora.tech`), `coora-backend` (`fa415a8`, pemutakhiran dokumentasi/OpenAPI ke `https://api.coora.tech`), dan `coora-knowledge` (`2cd753d`, mirror host API backend).
   - Pada `Coora_Proposal`, ke-3 tautan dan teks `https://20-205-4-142.sslip.io` (§4.2, §5.2, §6.1) diperbarui menjadi `https://api.coora.tech`, frasa `and a custom API subdomain` di §4.2 dihapus karena domain sudah aktif, serta seluruh SHA snapshot/referensi (`[20]–[22]`, §5.2, §5.5) diselaraskan ke `747cf7f`, `fa415a8`, dan `2cd753d` (khusus Table 4 tetap merujuk commit pagination `eb7fa0f`).

3. **Folder bukti publik Google Drive `[25]` (19 file) & snapshot DB produksi:**
   - Dibuat folder publik `Coora_Visual_Showcase_STACK2026` (`1fWxvbUeUnuXVsB0xnOVbVnyhI3I7-6T6`, akses `anyoneWithLink -> reader`) berisi **18 screenshot UI lossless (`2560x1600`)** (`01_Landing_Page.png`–`18_Workspace_Overview_Dark_Mode.png`, tanpa kompresi/crop) ditambah **`19_Live_DB_Aggregate_Snapshot.jpg`** (`1600x900`, `189,285 B`) dari Supabase SQL Editor (`29 Nov 2026 00:25 WITA`).
   - Hasil query agregat DB live (nol PII): **`373` akun terdaftar** (`364` aktif), `145` workspace, `367` membership, **`189` tugas Kanban**, `57` check-in tugas, **`344` pesan chat**, `13` voice note/lampiran chat, **`74` jadwal & slot availability**, **`66` file Google tertaut**, dan **`75` sesi voice room**.
   - Catatan konsistensi: Andika menyunting manual angka di §1.3 menjadi `350+ registered accounts [25]`, sedangkan Table 3 dan §6.1 mencantumkan angka persis `373` beserta metrik DB rinci. Deep-link `[25]` di dalam teks mengarah langsung ke berkas bukti terkait, sementara §5.5 dan References `[25]` menunjuk folder Drive.

4. **Cut-off Public Usability Testing (`n=200` valid, 27–29 Nov 2026):**
   - Dari `202` respons masuk pada Google Form `[24]` (`1KGrFsPLslwPeyJTvj2dDkOGLBm7e9swYUCA73rZDNFM`), `2` baris duplikat dibuang (`R147` & `R149`: email identik, nomor HP sama dengan `R110`, komentar identik `"Meal Planner"`), menyisakan **`200` respons valid**: `152` (`76%`) mahasiswa (`143` D3/D4/S1 + `9` D1/D2), `48` `"Other"`, serta `107` (`54%`) menguji lewat ponsel (`95` Android, `14` iOS).
   - Sebanyak `146/200` (`73%`) sebelumnya memakai chat grup + Google Docs/Drive terpisah. Skor rata-rata: **rating keseluruhan `4.41/5`** (`187` / `93.5%` beri `4–5`; khusus mahasiswa `4.43/5`), **niat pakai `4.32/5`** (`171` / `85.5%` beri `4–5`), **ease of first use `4.03/5`**, **Availability ease `4.04/5`**. Kejelasan pemilik/deadline/blocker Kanban `189` (`95%`; `89` <1 menit), membuka Google Docs/Sheets/Slides di Coora `171` (`86%`, dengan `68` / `40%` memilih *Open in Google*), dan `191` (`96%`) menilai lebih baik dari chat + Docs terpisah (`121` jauh lebih cepat).
   - Ringkasan keluhan terbuka di §6.1 diperbarui dari `200` baris valid: bug ketik/duplikat huruf Android (`5`), lag/loading lambat (`16`), layout mobile sempit/terpotong (`14`), kendala Google Drive/file (`6`), dan permintaan fitur search/filter/sort (`8`).

## Verifikasi

- **Live backend (`https://api.coora.tech`):** `GET /api/v1/health` -> `HTTP/2 200` (`{"db":"ok","status":"ok"}`); `POST /api/v1/auth/login` -> `403`; `GET /api/v1/auth/me` -> `401`; `GET /api/v1/auth/google/url` -> `410`.
- **Frontend (`coora-frontend@747cf7f`):** Pemeriksaan `git diff eb7fa0f..747cf7f -- lib/ test/` mengonfirmasi hanya 2 baris host API (`lib/core/api.dart`, `test/auth_integration_test.dart`) yang berubah; SDK `flutter` tidak terpasang pada mesin lokal ini sehingga `flutter analyze`/`flutter test` tidak dijalankan lokal setelah pull `747cf7f`.
- **Ekspor PDF `Coora_Proposal` (`proposal_p41.pdf`):** Terverifikasi tepat **`13` halaman** (Hal. `1` Cover, Hal. `2–11` tepat `10/10` isi bernomor `1–10`, Hal. `12` References `[1]`–`[25]`, Hal. `13` Appendix), `25/25` referensi tersitasi, `0` uncited, `0` semicolon (`;`), `0` teks `< 11 pt`, `0` override `#010101` polos, `0` sisa `sslip.io` (teks maupun URL), seluruh `[24]`/`[25]` link aktif.
- **Pengecekan eksternal yang dilaporkan pengguna:** Turnitin `1%`; laporan GPTZero menampilkan `49%` (*Human Generated*), tetapi OCR berhenti di §5.2 akibat bug looping teks pita bawah cover bergambar sehingga §5.3–§7.3 belum terscan pada laporan tersebut.
- **Validasi vault:** `python3 tools/check_vault.py` pada worktree sebelum commit -> lulus (`OK: tautan aktif, PDF sumber, dan penanda konflik.`).

## Keterbatasan dan handoff

- **Wajib sebelum submission 30 Nov 2026 23:59 WIB:**
  1. Pisahkan salinan publik `[24]` yang bebas PII (hapus kolom `O` screenshot, `Q` Gmail, `R` WhatsApp — dan bila `R147` & `R149` dihapus langsung di sheet baru, sesuaikan narasi `"Of 202 responses..."`), lalu tukar ke-6 tautan `[24]` pada `Coora_Proposal`.
  2. Mutakhirkan tab ringkasan (`Public_Testing_Summary` `n=200` + snapshot DB `373`) di Sheet `[23]` (`1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ`).
  3. Terapkan status tuntas pada §5.2 poin 3 (mengganti kalimat `"Before 30 November submission..."`), rapikan tanggal freeze (`29/30 Nov 2026`), dan perbarui SHA `[22]` pada §5.5 serta References `[22]` saat freeze final.
  4. Perbaikan manual Google Docs oleh Andika: Cover (`TEAM OXALPHA` -> `TEAM 0XALPHA` dan margin kanan nama `Art Darrell Ridel Rumagit`), tempel template resmi [Declaration of Originality](https://s.id/DeclarationOfOriginalitySTACK2026) bertanda tangan di Hal. `13`, verifikasi akses *Anyone with the link can view* pada `[18]`, `[19]`, `[23]`, `[24]` (baru), dan `[25]` lewat tab Incognito, serta rekam video demo berbahasa Inggris (`<= 2` menit, `>= 1080p`) sebelum ekspor PDF final `13` halaman.
