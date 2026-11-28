# Revisi proposal Semifinal, rekap public testing n=162, dan keputusan AI auto-delegation

- Waktu UTC: 2026-11-28T08:02:52.862000+00:00
- Area: pm
- Status: keputusan PM diterapkan pada `Coora_Proposal` dan `Public_Testing_Summary` (snapshot 28 Nov 2026)
- Branch: memory/pm/proposal-20261128
- Referensi kode: coora-frontend@eb7fa0f, coora-backend@0f200e0
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]] · [[Coora - Rencana dan Validasi]] · [[Coora - Penilaian Proyek]]

## Konteks dan perubahan

Pada **28 November 2026**, dilakukan peninjauan proposal terhadap *Handbook STACK 2026* terbaru (`14yEBKT0rSiI5zwNnSFJD4GH9t8vdTcSW6MhYM7Tyveo`), pembaruan menyeluruh pada `Coora_Proposal` (`1SDmsRv-xoks4QbgyFBGCMUMwo6OEBhYnVZzkXekJtbs`), rekap anonim uji publik ke `Coora_QA_and_Public_Testing_2026` (`1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ`), serta beberapa keputusan produk dan strategi submission oleh PM (Andika).

1. **Sinkronisasi kode terbaru & kualitas tulisan `Coora_Proposal`:**
   - Referensi commit diperbarui ke `coora-frontend@eb7fa0f` (pagination daftar anggota di Overview `8+10` dan Manage `10+20` untuk workspace `60+` anggota) dan `coora-backend@0f200e0` (aturan hygiene akun uji live DB & pengecualian `26` akun historis `@coora.test` dalam pelaporan).
   - Seluruh ukuran font pada tabel (`9.5 pt` -> `11 pt`), caption tabel (`10 pt` -> `11 pt`), dan References (`10.5 pt` -> `11 pt`) dinaikkan menjadi minimal **`11 pt`** tanpa mengubah template halaman maupun cover bergambar.
   - Tabel alternatif (Table 2) ditambah baris **WhatsApp / LINE chat** (alat utama `118/162` atau `73%` peserta uji publik), prose menyinggung Trello/Notion, dan klaim Google Workspace dikoreksi agar akurat.
   - Bagian §3.2–§3.3 memisahkan tegas fitur **built** vs **not built** (termasuk pengungkapan bahwa tipe link Forms/Keep ada di kode frontend di balik flag nonaktif); §4 membersihkan jargon internal dan duplikasi daftar versi paket; §6.5 menambahkan rincian tier biaya operasional (Vercel/Supabase/LiveKit free tier, Azure for Students / VPS ~USD 5/bulan) serta perawatan pasca-lomba; §7.2 mengungkapkan tool dan peran AI secara terbuka (OpenAI Codex, Claude Opus 5.5, Google Antigravity, serta `29/33` commit frontend dengan trailer co-author Claude).

2. **Rekap Public Usability Testing (snapshot 28 Nov 2026 13:53 WIB):**
   - Dari `164` respons mentah pada Google Form publik (`1KGrFsPLslwPeyJTvj2dDkOGLBm7e9swYUCA73rZDNFM`), `2` entri yang mengulang email/nomor telepon entri sebelumnya dibuang, menyisakan **`162` respons valid** (`124` mahasiswa / `77%`, `38` Lainnya, `92` mobile / `57%`).
   - Rekap anonim (`R-001`–`R-162`, tanpa PII, teks bebas, atau screenshot) diisi ke tab `Public_Testing_Summary` pada `Coora_QA_and_Public_Testing_2026`: rating keseluruhan `4.38/5`, niat pakai `4.27/5`, kemudahan awal `3.96/5`, Availability `4.00/5`, kejelasan Kanban `95%`, embed Drive terpakai `85%`, dan `94%` menilai Coora lebih baik daripada chat + Docs terpisah.
   - Keterbatasan metode diungkap jujur di §6.1 & Table 4: sampel *self-selected* dan berinsentif (undangan Google AI Pro 1 bulan), tanpa kelompok kontrol maupun pengukuran waktu tugas, serta merinci keluhan bug terbuka (`4` glitch ketik Android, `8` lag/lambat, `11` layout mobile terpotong/sempit, `5` error akses/file Google Drive, `4` permintaan search/sort).

3. **Keputusan PM (28 November 2026):**
   - **Perubahan desain Final Day Task 1 (AI Voice Room):** Gemini merangkum diskusi audio di Voice Room dan **secara otomatis mendelegasikan pembagian tugas beserta tenggat yang terdeteksi ke Kanban Task Board + Calendar** (tetap bisa diedit/dihapus anggota setelahnya, dengan kontrol consent peserta, kuota harian server-side, penghapusan buffer sementara, dan deduplikasi retry). Seluruh bagian proposal (§1.3, §3.2, §3.3, §3.4, §5.4) telah diselaraskan ke alur ini.
     - *Catatan konflik terbuka:* Keputusan ini berbeda dari teks abstrak Preliminary (`0xAlpha_Abstract.pdf`) dan [[PRD]] / [[Coora - Roadmap Semifinal dan Final]] lama yang sebelumnya menyatakan AI hanya membuat draf/saran dan tidak otomatis memasukkan tugas ke Kanban. Konflik dicatat terbuka di sini; pemutakhiran [[PRD]] perlu dikoordinasikan terpisah tanpa mengubah PDF abstrak final.
   - **Format §5.4 Planned Final Day Tasks:** Menghapus label `Owner:` / nama anggota di tiap butir task; penulisan difokuskan pada uraian kerja dan verifikasi teknis yang ringkas.
   - **Strategi validasi Semifinal:** Uji perbandingan waktu mini di-skip untuk Semifinal (diposisikan sebagai rencana tahap Final bila lolos Top 10). Penekanan bukti Semifinal difokuskan pada skala deploy publik nyata (target *cut-off* `200+` responden form dan `300+` akun terdaftar nyata di DB setelah mengecualikan `26` akun historis `@coora.test`).
   - **Pemisahan referensi `[18]` dan `[19]`:** `[18]` khusus matriks QA (`Coora_QA_and_Public_Testing_2026`), sedangkan `[19]` khusus hasil uji publik (sementara tertaut ke sheet form privat — wajib ditukar ke salinan anonim tanpa kolom `O` screenshot, `Q` Gmail, `R` WhatsApp sebelum submit).

## Verifikasi

- Ekspor PDF `Coora_Proposal` terverifikasi tepat **`13` halaman** (Hal. `1` Cover bergambar utuh, Hal. `2–11` tepat **`10/10`** halaman isi bernomor `1–10`, Hal. `12` References `[1]`–`[19]` muat 1 halaman penuh, Hal. `13` Appendix).
- Pemeriksaan JSON body Google Docs mengonfirmasi **`0` teks di bawah `11 pt`**.
- Pemeriksaan visual PNG mengonfirmasi tata letak rapi di seluruh halaman termasuk Table 2 (5 baris, background bersih), §3, §5.4, References `[1]`–`[19]`, dan Appendix.
- Verifikasi rumus `Public_Testing_Summary!A4:L4`: `Resp (n)=162`, `M1 Clear=95%`, `Avg Schedule=4.0`, `Avg Ease=4.0`, `Prefer=94%`, `Use-intent=4.27`, `Rating=4.38`.
- Validasi vault `python3 tools/check_vault.py` dijalankan pada worktree sebelum commit.

## Keterbatasan dan handoff

- **Wajib sebelum 30 Nov 2026 23:59 WIB:**
  1. Ganti Hal. `13` dengan template resmi *Declaration of Originality* (`s.id/DeclarationOfOriginalitySTACK2026`) bertanda tangan seluruh 4 anggota.
  2. Ganti tautan `[19]` dari sheet form privat ke salinan anonim tanpa kolom PII (`O/Q/R`) dan pastikan akses *Anyone with the link can view* pada `[2]`, `[18]`, `[19]`.
  3. Tutup *cut-off* `200+` responden + tarik `COUNT(*)` akun nyata dari DB (mengecualikan `26` akun `@coora.test`), lalu perbarui angka di §2.4, §6.1, Table 4, dan `[19]` (serta bersihkan §5.2 poin 3).
  4. Opsional/peningkat skor: sisipkan diagram arsitektur (§4) dan kolase UI live (tetap `<= 10` halaman isi), jalankan ulang Lighthouse Mobile pada `eb7fa0f`, serta rekam video English `<= 2` menit (`>= 1080p`).
- **Tindak lanjut dokumen inti:** Selaraskan [[PRD]] dan [[Coora - Roadmap Semifinal dan Final]] pada PR/commit terkoordinasi bila desain AI auto-delegation ke Kanban + Calendar dikonfirmasi permanen oleh tim untuk Final Day.
