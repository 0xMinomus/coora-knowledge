# Undangan collaborator adrr-dev dan NeffexRa ke tiga repo

- Waktu UTC: 2026-11-20T05:34:04.005988+00:00
- Area: pm
- Status: dilaksanakan atas instruksi eksplisit Andika; enam undangan menunggu penerimaan
- Branch: memory/pm/collaborators-20261120
- Referensi kode: GitHub REST collaborators dan invitations, 20 November 2026
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika meminta akses penuh untuk akun GitHub adrr-dev dan NeffexRa pada
coora-frontend, coora-backend dan coora-knowledge milik 0xMinomus.
Identitas kedua akun diverifikasi melalui GitHub API sebelum undangan dikirim.
Ketiganya adalah repository private milik akun personal (owner.type=User).
Pada model personal GitHub hanya ada owner dan collaborator baca/tulis;
role admin terpisah tidak tersedia seperti pada repository organisasi.
Dikirim enam undangan collaborator dengan permission=push; respons API permissions=write.
Tidak memindahkan repo ke organisasi dan tidak mengubah proteksi branch atau AGENTS.md.

Catatan ini menggantikan status penundaan undangan pada [[Coora - Memori Proyek]]
dan [[Coora - Status Repository]] untuk kedua akun tersebut saja.
Username tidak dipetakan ke nama/peran Anggra atau Art karena belum dikonfirmasi.

## Verifikasi

PUT /repos/0xMinomus/{repo}/collaborators/{username} berhasil untuk enam kombinasi.
GET /repos/0xMinomus/{repo}/invitations sesudah penulisan mengonfirmasi dua undangan
pending dengan permissions=write pada masing-masing repo.

| Repo | Akun | Invitation ID | Status saat verifikasi |
| --- | --- | --- | --- |
| coora-frontend | adrr-dev | 345070041 | write; pending |
| coora-frontend | NeffexRa | 345070051 | write; pending |
| coora-backend | adrr-dev | 345070053 | write; pending |
| coora-backend | NeffexRa | 345070056 | write; pending |
| coora-knowledge | adrr-dev | 345070059 | write; pending |
| coora-knowledge | NeffexRa | 345070063 | write; pending |

Sumber batas permission: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository
Pemeriksaan Markdown dan checksum: tools/check_vault.py, hasil dicatat pada commit/PR ini.
Tidak menjalankan pengujian produk karena tidak ada perubahan kode produk.

## Keterbatasan dan handoff

Kedua akun harus menerima setiap undangan melalui notifikasi/email GitHub atau halaman
invitations masing-masing repository. Belum mengklaim akses aktif/undangan sudah diterima.
Keduanya dapat bekerja dengan hak collaborator setelah menerima, sesuai aturan PR/proteksi.
Tidak ada undangan untuk akun lain; tidak mengubah dokumen inti bersama.
