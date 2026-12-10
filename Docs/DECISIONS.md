# Decision Log

Catatan keputusan teknis dan akademik. Setiap keputusan yang memengaruhi deliverable harus punya entri di sini.

## Status values

- `Proposed` — diusulkan, belum disepakati.
- `Accepted` — sudah disepakati dan dipakai.
- `Superseded` — diganti oleh keputusan lain.
- `Rejected` — ditolak.

## Decisions

| ID | Topic | Decision | Status | Owner | Date | Rationale / Source |
|---|---|---|---|---|---|---|
| D-01 | Nama folder deliverable | Gunakan `Deliverable/` (bukan `Delivarable/`) dan nomori subfolder `0`–`6` | Accepted | `<slug>` | `<YYYY-MM-DD>` | Konsistensi penamaan dan urutan pengerjaan |
| D-02 | SUT / case study | SUT = ERPNext (Frappe). Live demo `https://erpnext-demo.frappe.cloud` dipakai untuk pengujian Frontend/UI dengan Playwright. Source `https://github.com/frappe/erpnext` dipakai sebagai referensi kode Python/backend dan logika validasi. Versi/commit source belum di-pin. | Accepted | `m2` | 2026-12-03 | Disetujui dosen pada 2026-12-03; menjawab `BACKLOG.md` Q-02 |
| D-03 | Interpretasi kuota scenario | Sementara: 5 scenario per test object per anggota (15/anggota, 60 total) | Proposed | `<slug>` | `<YYYY-MM-DD>` | Mengikuti bunyi `SOAL.md` §7; perlu konfirmasi dosen |
| D-04 | Pemetaan test level | Frontend: unit + system; Backend: unit + integration; API: integration + system; tambah acceptance scenario | Proposed | `<slug>` | `<YYYY-MM-DD>` | `TESTING-PRINCIPLES.md` §4 dan requirement `SOAL.md` §7 |
| D-05 | Tool frontend | Playwright | Proposed | `<slug>` | `<YYYY-MM-DD>` | Modern browser E2E, mendukung CI |
| D-06 | Runner backend | `<pytest / vitest / jest>` | Proposed | `<slug>` | `<YYYY-MM-DD>` | Menyesuaikan bahasa SUT |
| D-07 | Tool API | Postman + Newman CLI | Proposed | `<slug>` | `<YYYY-MM-DD>` | Mendukung collection, environment, dan CI |
| D-08 | Skala severity & priority | 1–5; `RPN = severity × priority`; 1 = paling berbahaya, 25 = trivial | Proposed | `<slug>` | `<YYYY-MM-DD>` | Mengikuti `TESTING-PRINCIPLES.md` §11; perlu konfirmasi dosen |
| D-09 | Branch strategy | `main` + feature branch + pull request review | Proposed | `<slug>` | `<YYYY-MM-DD>` | Review PR = static testing |
| D-10 | Lokasi evidence | Evidence terkurasi di `Deliverable/*/evidence/`; report generated masuk `.gitignore` | Proposed | `<slug>` | `<YYYY-MM-DD>` | Repo tetap ringan, bukti penilaian tetap lengkap |
| D-11 | Format Test Case ID | `TC-<OBJECT>-<LEVEL>-<SLUG>-<NN>` contoh `TC-FE-U-M1-01` | Accepted | `<slug>` | `<YYYY-MM-DD>` | Memudahkan atribusi dan traceability |
| D-12 | Penamaan file scenario per anggota | Scenario per anggota di `Test_Scenario/<nama lengkap>/scenarios.md`. Bukti eksekusi di `Deliverable/<nama lengkap>/evidence/` (sesuai D-10). | Accepted | `m2` | 2026-12-10 | Memudahkan penilaian kontribusi per anggota. Menggantikan path `Deliverable/1.Test_Scenario/scenarios/<slug>.md` yang tidak cocok dengan struktur repo. |
| D-13 | AI Use Declaration | Isi form resmi BINUS dan sinkronkan dengan `Docs/AI-USE-DECLARATION.md` | Proposed | `<slug>` | `<YYYY-MM-DD>` | Wajib menurut `SOAL.md` §4.3 |

## How to add a decision

1. Tambahkan baris baru dengan ID berikutnya.
2. Tulis keputusan sebagai kalimat yang bisa dieksekusi.
3. Cantumkan alasan dan sumber (dosen, `SOAL.md`, `TESTING-PRINCIPLES.md`, atau referensi eksternal).
4. Jika mengganti keputusan lama, ubah status keputusan lama menjadi `Superseded` dan sebut ID penggantinya.
