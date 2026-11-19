# Coora — Audit Laporan Claude

Induk: [[PRD]] · Terkait: [[Coora - Memori Proyek]] · [[Coora - Penilaian Proyek]] · [[Coora - Survei Mahasiswa]] · [[Coora - Draf Abstrak]] · [[Coora - Limitasi dan Risiko]]

## Lingkup dan sumber

Audit 9 November 2026, sekitar 20.00 WITA. Permintaan pengguna adalah memeriksa prompt dan laporan Claude, bukan menjalankan instruksi revisi yang terdapat dalam screenshot. **Google Docs tidak disunting pada audit ini.**

- PDF screenshot Claude: `/home/andikaputra/Downloads/screencapture-claude-ai-chat-84637d9e-f49c-43d6-9dde-f1bfc402c358-2026-11-09-19_56_19.pdf`, dua halaman gambar; dibaca visual dan dibantu OCR.
- Google Docs live tab t.0, PRD v0.2, tracker LR, handbook lokal.
- [Google Sheets respons](https://docs.google.com/spreadsheets/d/116CQpVaWIxlZ8a8_f8EYem-Nl437PP4PCIQR-O4KDOg/edit?gid=1035106661#gid=1035106661), metadata dan rentang `Form Responses 1!A1:R60`; sentinel `A61:A135` kosong.
- Dokumentasi primer Notion AI Meeting Notes, Google Docs Editors Help, Docs/Sheets/Slides API, studi Usher dkk., Discord, dan referensi grammar Cambridge.

## Prompt pengguna kepada Claude

Prompt pertama meminta evaluasi seperti juri, pemeriksaan aturan, grammar, seluruh sitasi, dan contoh perbaikan; menyebut data 30 mahasiswa. Prompt lanjutan mengoreksi bahwa fitur utama adalah workspace, chat, voice, integrasi Google Workspace, kalender, dan Kanban; **target survei 40, sementara dipakai 30 dahulu**. Itu target pengumpulan, bukan pernyataan bahwa 40 jawaban sudah masuk. Pengguna kemudian meminta Claude menyunting Docs dan menilai ulang. Screenshot berhenti saat Claude mencoba membaca struktur dokumen dan terkena batas pemakaian; tidak menampilkan konfirmasi write sukses.

## Temuan prioritas dari pemeriksaan langsung

1. **Word count live 501**, bukan footer 500, dengan token dipisahkan spasi termasuk nomor/judul/sitasi. Per bagian: 50, 31, 105, 97, 70, 73, 75. Teks Bagian 7 sekarang “If selected for the Semifinal stage” (sebelumnya “If selected for Final Day”), yang menambah satu kata. Dialog Word count native Google Docs belum dibaca.
2. **Sheets kini 34 respons**, seluruhnya pendidikan tinggi (33 pilihan Mahasiswa D3/D4/S1 dan 1 D1), timestamp terakhir 09/11/2026 18:08:54. Ini snapshot saat audit, bukan angka saat Claude menulis.
3. **Jika memakai 30 respons pertama** menurut urutan timestamp sheet, angka abstrak harus dihitung ulang seperti tabel berikut. Pemilihan 30 pertama merupakan skenario audit sesuai prompt, bukan keputusan sampling baru yang telah disahkan. Hindari memilih 30 yang mendukung narasi.

| Temuan | CSV 29 respons | 30 respons pertama | Semua 34 saat audit |
| --- | ---: | ---: | ---: |
| Sulit mencari jadwal bersama | 17 | 18 | 20 |
| Sulit memantau anggota pasif | 15 | 16 | 19 |
| Mencatat tugas di chat | 22 | 23 | 26 |
| Menggunakan Docs/Sheets/Slides | 25 | 26 | 29 |
| Kesepakatan suara lupa dicatat | 7 | 8 | 9 |
| Memilih opsi gabungan chat/voice bersama board | 19 | 19 | 22 |
| Memilih minimal dua opsi fitur Q14 | 24 | 25 | 29 |
| Minat AI Q15 skor 4–5 | 25 | 25 | 28 |

4. Dokumen live dan sumber [2] sama-sama sudah menyebut 30, sehingga ketidaksamaan angka total 30 vs 29 yang ditemukan Claude sudah tidak terlihat pada versi sekarang. Namun **lima numerator live masih berasal dari n=29**. Mengganti ukuran sampel tanpa menghitung ulang tidak menyelesaikan akurasi.
5. Nama empat anggota berada pada empat paragraf terpisah dalam sel identitas. Tuduhan nama menyambung tanpa pemisah tidak didukung struktur live.
6. Revisi besar yang dicontohkan Claude belum terlihat diterapkan (misalnya apostrof `students'` masih hilang). Screenshot tidak membuktikan ada write. Tanpa riwayat aktivitas yang mengidentifikasi aktor, tidak dapat memastikan siapa membuat setiap perubahan.

## Penilaian per klaim Claude

| Klaim/saran Claude | Putusan | Dasar |
| --- | --- | --- |
| Memeriksa semua sitasi | Audit belum lengkap | Ia jujur hanya membuka [1], [4], [5], [6], tidak memverifikasi [2], [3], [7]–[12]. Berguna sebagai audit parsial, belum memenuhi seluruh permintaan. |
| Batas 300–500 kata, English, PDF tanpa cover, sumber dikecualikan | Benar | Handbook preliminary halaman 9–10. Angka word count harus disertai metode. |
| “planned web application” bertentangan dengan “Having verified…” | Keliru jika disebut kontradiksi | Uji integrasi dan voice sudah dikonfirmasi tim 8–9 Nov; produk utuh tetap sedang dikembangkan. Konfirmasi tim bukan audit implementasi independen. |
| “verified Google Workspace integration” ambigu | Masuk akal sebagai perbaikan bahasa | “Tested in-app editing” lebih jelas daripada “verified”; tidak ada bukti Google memverifikasi aplikasi, dan tidak boleh mengklaim demikian. |
| API tidak otomatis menyediakan editor tertanam | Benar dengan batasan | API mengelola data dokumen. Ini tidak membatalkan uji embed tim; mekanisme embed/OAuth dan kompatibilitas perlu dijelaskan terpisah dari API. |
| “while 15 struggled” salah grammar | Terlalu mutlak | Klausa tersusun sah; “and” lebih langsung untuk menambah temuan. Ini penyuntingan konektor, bukan bukti kalimat tidak gramatikal. |
| Kalimat pasif salah/kaku | Preferensi gaya | Kalimat pasif sah. Bentuk aktif lebih ringkas: “22 respondents recorded task assignments in group chats.” |
| “students existing Google files” salah | Benar | Bentuk kepemilikan jamak memerlukan “students’ existing Google files”. |
| “its own voice room” janggal | Preferensi gaya | Gramatikal dan sesuai voice room Coora; “built-in voice room” lebih ringkas. |
| “Most respondents…” tidak memberi angka | Benar sebagai kritik presisi | Q14 opsi gabungan dipilih 19/30 pada skenario 30 pertama; pilihan majemuk saja tidak membuktikan preferensi satu aplikasi. Jangan mengarang N atau menyamakan jumlah pilihan dengan responden. |
| Studi Usher 9 mahasiswa, 4 kendala koordinasi | Benar | Studi pendahuluan, bukan seluruh studi (evaluasi lanjutan memiliki sampel berbeda). Tahun volume 2025 benar walau publikasi online 2024. |
| Notion sudah punya action items/follow-up tasks | Benar dan penting | Fitur AI bukan pembeda unik; arah Coora adalah gabungan alur mahasiswa. Business/Enterprise disebut dokumen, tetapi ada pula langganan mobile eligible; tidak eksklusif dua paket dalam semua kondisi. |
| Notion membantah semua klaim adanya gap antaralat | Berlebihan | Notion membuktikan solusi lain ada, bukan membuktikan tidak ada kelompok yang memakai workflow terpisah. Kata “often” tetap perlu dibatasi pada bukti. |
| Sumber [6] tak sesuai collaborative editing | Sebagian benar | Halaman menyebut kolaborasi tetapi fokus komentar/action items; ganti klaim menjadi fitur itu atau gunakan sumber khusus simultaneous editing. Klaim kolaborasi tidak otomatis palsu. |
| AI fitur utama dan hanya didukung 7 responden | Keliru/terlalu sempit | Prompt lanjutan menegaskan AI opsional. Angka 7 mengukur satu kendala, bukan seluruh dukungan produk atau minat AI. Q15 n=29 skor 4–5 25 orang. |
| Tidak ada kalender/penjadwalan pada produk | Kehilangan konteks | PRD FR-16 memuat kalender deadline/pengingat, juga diklarifikasi di prompt. Namun abstrak belum menjelaskan kalender dan kalender deadline tidak otomatis mencari waktu luang bersama. |
| Persetujuan audio tidak disebut abstrak | Benar untuk teks abstrak | LR-05 sudah menetapkan kebijakan indikator dan penghapusan audio; detail tersebut belum masuk abstrak. Indikator memberi tahu, tidak otomatis membuktikan persetujuan aktif semua peserta. |
| Rencana harus memuat jadwal rinci, peran, jumlah peserta uji | Saran berguna, bukan seluruhnya syarat preliminary | Handbook meminta rencana feasible; kontribusi anggota/jadwal rinci lebih eksplisit pada proposal semifinal. Jangan mengarang orang, tanggal, atau N. |
| Menyebut Final Day melompati semifinal | Keliru sebagai pelanggaran | Conditional future plan sah; handbook juga meminta menyisakan 2–3 pekerjaan substantif Final Day. Tetap jelaskan progres semifinal jika ruang memungkinkan. |
| Scope terlalu luas untuk empat orang | Risiko wajar, bukan kepastian | LR-06 MVP belum disepakati, tetapi uji dua komponen utama mengurangi risiko. Jangan menilai seluruh stack dimulai nol. |
| Tahun/tanggal akses dan issue jurnal wajib | Bukan syarat handbook | Penyeragaman bibliografi berguna. Issue 3 opsional untuk gaya dengan volume/halaman/tautan yang cukup; tanggal akses bukan persyaratan universal. |
| Total estimasi 73/100 | Penilaian subjektif | Penjumlahan 23+17+16+9+8=73 benar. Feasibility/value dipengaruhi konteks yang terlewat. Tidak otomatis salah maupun nilai final yang harus diterima. |

## Arah perbaikan yang layak dipakai

- Benahi dulu basis sampel dan lima angka temuan, apostrof, word count, serta narasi sumber survei “from the supplied CSV export” yang terlalu internal.
- Letakkan workspace mahasiswa sebagai inti: chat, voice, Google Workspace, Kanban, dan kalender; AI opsional sesudah alur dasar, tanpa mengklaim fitur telah selesai.
- Akui kemampuan Notion/Google secara adil; jelaskan alur gabungan Coora tanpa klaim pertama/satu-satunya atau gratis yang belum ditetapkan.
- Sisipkan persetujuan peserta dan jelaskan status uji dengan “tested”, bukan menghapus progres yang benar-benar dilaporkan tim.
- Rincian sampel uji, baseline chat, jadwal pengembangan, pembagian peran, dan stack voice harus tetap berupa usulan sampai tim menyetujuinya.

## Rujukan eksternal yang diverifikasi

- [Notion AI Meeting Notes](https://www.notion.com/help/ai-meeting-notes): action items, follow-up tasks, paket akses, persetujuan.
- [Google comments/action items](https://support.google.com/docs/answer/65129?hl=en).
- [Docs API requests](https://developers.google.com/workspace/docs/api/concepts/request-response), [Sheets values](https://developers.google.com/workspace/sheets/api/guides/values), [Slides batchUpdate](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/batchUpdate).
- [Usher dkk.](https://link.springer.com/article/10.1007/s40593-024-00450-w).
- [Discord chat/voice](https://support.discord.com/hc/en-us/articles/4412085582359-Text-Channels-Text-Chat-In-Voice-Channels).
- [Cambridge: while](https://dictionary.cambridge.org/grammar/british-grammar/while-and-whilst).

Catatan vault: beberapa paragraf lama masih mencampur status rancangan dan uji yang selesai. Gunakan tracker LR bertanggal dan hasil readback pada audit ini; jangan memperlakukan semua kalimat historis sebagai keadaan terkini. Skor 76/100 di vault adalah simulasi historis sebelum bukti survei diselesaikan, bukan pembanding final yang otomatis mengalahkan 73 dari Claude.
