# Deliverable 0 — Project Setup & Initial Progress Report

> **Status:** TEMPLATE. Isi sebelum Deliverable 1.
> **Owner:** `<Nama / NIM>`

## 1. Ringkasan

Dokumen ini mencatat siapa yang melakukan setup repository, struktur awal yang dibuat, environment yang disiapkan, serta progress awal kelompok sebelum Deliverable 1.

## 2. Identitas kelompok

| Item | Value |
|---|---|
| Nama kelompok | `<nama kelompok>` |
| Case study / SUT | `<nama SUT>` |
| Jumlah anggota | `4` |
| Koordinator | `<nama / NIM>` |
| Repository | `<link repo>` |

Detail anggota ada di `Docs/TEAM.md`.

## 3. Repo setup

| Item | Detail |
|---|---|
| Dibuat oleh | `<nama / NIM>` |
| Tanggal setup | `<YYYY-MM-DD>` |
| Branch utama | `<main / master>` |
| Strategi branch | `<main + feature branch + PR>` |
| `.gitignore` | `<status / perubahan yang direncanakan>` |
| Folder yang dibuat | `Docs/`, `Deliverable/`, `Src/`, `Project/`, `Keys/`, `Plugins/` |
| CI | `<GitHub Actions / belum>` |
| Bug tracker | `<GitHub Issues / Jira / Trello / belum>` |

## 4. Struktur awal

```text
FinalProjectSystemTestingKelompok9/
├─ Course/
├─ Docs/
├─ Deliverable/
├─ Project/
├─ Src/
├─ Keys/
├─ Plugins/
├─ .gitignore
└─ LICENSE
```

## 5. SUT / case study

| Item | Detail |
|---|---|
| Nama SUT | `<nama>` |
| Deskripsi | `<deskripsi>` |
| Versi / commit | `<version / commit>` |
| Frontend URL | `<URL>` |
| API base URL | `<URL>` |
| Alasan pemilihan | `<alasan>` |
| Status akses | `<Ready / Not ready>` |

## 6. Environment & tools

| Layer | Tool | Version | Status |
|---|---|---|---|
| Frontend E2E | Playwright | `<version>` | `<Installed / Planned>` |
| Frontend unit | `<Vitest / Jest / TBD>` | `<version>` | `<Installed / Planned>` |
| Backend | `<pytest / vitest / jest>` | `<version>` | `<Installed / Planned>` |
| API | Postman + Newman | `<version>` | `<Installed / Planned>` |
| CI | GitHub Actions | N/A | `<Configured / Planned>` |

Detail ada di `Docs/ENVIRONMENT.md`.

## 7. Rencana pembagian awal

| Member | Slug | Frontend | Backend | API | Total target |
|---|---|---|---:|---:|---:|
| `<Nama 1>` | `m1` | 5 | 5 | 5 | 15 |
| `<Nama 2>` | `m2` | 5 | 5 | 5 | 15 |
| `<Nama 3>` | `m3` | 5 | 5 | 5 | 15 |
| `<Nama 4>` | `m4` | 5 | 5 | 5 | 15 |

> Interpretasi kuota masih perlu dikonfirmasi. Lihat `Docs/BACKLOG.md` `Q-01`.

## 8. Progress awal

| Area | Status | Catatan |
|---|---|---|
| Repo & struktur | `<Done / WIP / TBD>` | `<catatan>` |
| Team & ownership | `<Done / WIP / TBD>` | `<catatan>` |
| SUT dipilih | `<Done / WIP / TBD>` | `<catatan>` |
| Environment siap | `<Done / WIP / TBD>` | `<catatan>` |
| Test plan awal | `<Done / WIP / TBD>` | `<catatan>` |
| Scenario D1 | `<Done / WIP / TBD>` | `<catatan>` |

## 9. Risiko & blocker

| Risiko / blocker | Dampak | Response | Owner |
|---|---|---|---|
| `<risiko>` | `<dampak>` | `<mitigasi>` | `<slug>` |

## 10. Next steps

- [ ] Finalisasi nama, NIM, slug, dan role di `Docs/TEAM.md`.
- [ ] Konfirmasi SUT dan versi yang di-pin.
- [ ] Selesaikan setup environment frontend, backend, dan API.
- [ ] Isi `Docs/TEST-PLAN.md` dan `Docs/TEST-LEVEL-MATRIX.md`.
- [ ] Mulai scenario D1 per anggota.
- [ ] Review `Deliverable/0.Project_Setup/REPORT.md` oleh anggota lain.

## 11. Kontributor

| Nama | NIM | Bagian | Evidence |
|---|---|---|---|
| `<Nama>` | `<NIM>` | Repo setup | `<commit / screenshot>` |
| `<Nama>` | `<NIM>` | Environment | `<commit / screenshot>` |
| `<Nama>` | `<NIM>` | Dokumentasi | `<commit>` |

## 12. Evidence

Simpan screenshot/link di `Deliverable/0.Project_Setup/evidence/`.

- Repo structure: `<path / link>`
- Git commit awal: `<link>`
- Environment screenshot: `<path / link>`
- SUT running: `<path / link>`
