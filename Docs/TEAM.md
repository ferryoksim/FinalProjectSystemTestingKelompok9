# Team & Ownership

> **Status:** TEMPLATE. Ganti semua placeholder dengan data asli sebelum Deliverable 1.

## 1. Members

| Nama lengkap | NIM | Slug | Role | Test ownership | Status |
|---|---|---|---|---|---|
| `<Nama Anggota 1>` | `<NIM>` | `m1` | `<Role>` | Frontend + Backend + API | TBD |
| `<Nama Anggota 2>` | `<NIM>` | `m2` | `<Role>` | Frontend + Backend + API | TBD |
| `<Nama Anggota 3>` | `<NIM>` | `m3` | `<Role>` | Frontend + Backend + API | TBD |
| `<Nama Anggota 4>` | `<NIM>` | `m4` | `<Role>` | Frontend + Backend + API | TBD |

Catatan: slug `m1`–`m4` bersifat sementara. Setelah nama anggota fix, slug boleh diganti dengan inisial (mis. `ali`, `bob`, `cit`, `dee`) asalkan dipakai konsisten di seluruh repo.

## 2. Suggested roles

Pilih dan isi satu role utama per anggota. Role boleh dirangkap bila kelompok hanya terdiri dari 4 orang.

| Role | Tanggung jawab |
|---|---|
| Coordinator | Menjaga timeline, membagi task, menjadi penghubung ke dosen. |
| Repo & CI | Setup repo, branch protection, `.gitignore`, workflow CI. |
| Test designer | Menjaga konsistensi test scenario, technique, dan traceability. |
| Automation lead | Menjaga konfigurasi Playwright, pytest/vitest/jest, dan Postman/Newman. |
| Bug & evidence | Menjaga bug report, severity/priority, dan kurasi evidence. |
| Documentation | Menjaga `REPORT.md`, konsistensi istilah, dan AI Use Declaration. |

## 3. Per-member quota

> Interpretasi kuota masih perlu dikonfirmasi. Lihat `BACKLOG.md` pertanyaan `Q-01`.

Target yang dipakai sementara: **5 scenario per test object per anggota**.

| Member | Frontend | Backend | API | Total |
|---|---:|---:|---:|---:|
| `m1` | 5 | 5 | 5 | 15 |
| `m2` | 5 | 5 | 5 | 15 |
| `m3` | 5 | 5 | 5 | 15 |
| `m4` | 5 | 5 | 5 | 15 |
| **Total** | **20** | **20** | **20** | **60** |

## 4. Attribution rules

- Setiap artifact di `Deliverable/` wajib mencantumkan owner di `REPORT.md`.
- Setiap test case memakai slug anggota di ID, contoh: `TC-FE-U-M1-01`.
- Setiap evidence memakai pola: `YYYYMMDD-<TC-ID>-<slug>.<ext>`.
- Setiap commit message mencantumkan deliverable dan slug, contoh: `[D1][m1] tambah 5 scenario frontend`.
- Pull request harus direview anggota lain. Review ini dihitung sebagai static testing.
- `CONTRIBUTIONS.md` adalah master tracker. Jika ada perbedaan antara `REPORT.md` dan `CONTRIBUTIONS.md`, `CONTRIBUTIONS.md` yang dianggap benar sampai diperbaiki.
