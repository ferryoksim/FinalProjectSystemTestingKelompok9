# Open Questions & Backlog

Daftar pertanyaan yang belum terjawab dan pekerjaan yang belum dijadwalkan. Setiap pertanyaan harus punya owner dan status.

## 1. Questions to confirm

| ID | Question | Why it matters | Owner | Due | Status | Resolution |
|---|---|---|---|---|---|---|
| Q-01 | Apakah 5 scenario dihitung per test object per anggota (15/anggota) atau 5 total per anggota? | Menentukan jumlah scenario dan beban kerja | `<slug>` | Sebelum D1 | Open | |
| Q-02 | SUT / case study apa yang dipakai dan versi mana yang di-pin? | Semua test harus mengarah ke versi SUT yang sama | `<slug>` | Sebelum D1 | Closed | SUT = ERPNext. Frontend: live demo `https://erpnext-demo.frappe.cloud`. Referensi kode: `https://github.com/frappe/erpnext`. Versi/commit belum di-pin (lihat DECISIONS D-02). |
| Q-03 | Apakah `Deliverable/0.Project_Setup` perlu disubmit terpisah atau hanya dokumen internal? | Menentukan format report progress awal | `<slug>` | Sebelum D1 | Open | |
| Q-04 | Apakah acceptance test wajib punya scenario contoh? | Rubrik meminta "setiap test level" | `<slug>` | Sebelum D1 | Open | |
| Q-05 | Tool bug tracker apa yang dipakai (GitHub Issues, Jira, Trello, spreadsheet)? | Criterion 4 membutuhkan real case dari tracker sendiri | `<slug>` | Sebelum D4/D5 | Open | |
| Q-06 | Apakah skala severity/priority 1–5 dan RPN = severity × priority disetujui dosen? | Menentukan format bug report | `<slug>` | Sebelum D5 | Open | |
| Q-07 | Frontend unit/component test pakai runner apa? | Playwright fokus E2E; unit komponen butuh Vitest/Jest | `<slug>` | Sebelum D3 | Open | |
| Q-08 | Case study pilot rollout mana yang dipakai untuk D6? | Harus nyata dan bisa dirujuk | `<slug>` | Sebelum D6 | Open | |
| Q-09 | Apakah test scenario boleh ditulis dalam Bahasa Indonesia atau harus Inggris? | Konsistensi penulisan deliverable | `<slug>` | Sebelum D1 | Open | |
| Q-10 | Apakah setiap anggota wajib punya test di semua level, atau level boleh didistribusikan? | Menentukan `TEST-LEVEL-MATRIX.md` | `<slug>` | Sebelum D1 | Open | |

## 2. Parking lot

Ide atau pekerjaan yang belum diprioritaskan.

- `<ide / task>`
- `<ide / task>`

## 3. How to use

- Satu pertanyaan = satu baris.
- Isi `Resolution` hanya setelah ada jawaban yang jelas dan sumbernya.
- Jika jawaban mengubah cara kerja, catat juga di `DECISIONS.md`.
- Jangan hapus pertanyaan yang sudah terjawab; ubah status menjadi `Closed` dan isi resolution.
