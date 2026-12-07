# Automation Testing Technique Analysis

> **Deliverable:** 3
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

Dokumen ini menganalisis teknik automation testing yang cocok untuk SUT `<nama SUT>` dan menjelaskan kesesuaiannya dengan kebutuhan proyek.

## 1. What to automate

| Kandidat | Object | Alasan otomatisasi | Prioritas |
|---|---|---|---|
| Repetitive regression test | Frontend | Sering dijalankan ulang | `<High / Medium / Low>` |
| Test dengan banyak data | Backend, API | Cocok untuk data-driven | `<High / Medium / Low>` |
| Critical business flow | Frontend, API | Risiko tinggi | `<High / Medium / Low>` |
| Deterministic pass/fail test | Semua | Hasil jelas | `<High / Medium / Low>` |
| Exploratory / usability | Frontend | Tetap manual | `<Manual>` |

## 2. Framework style

| Style | Kandidat? | Kelebihan | Kekurangan | Keputusan |
|---|---|---|---|---|
| Linear | `<Yes / No>` | Cepat dibuat | Sulit dirawat | `<dipakai / tidak>` |
| Modular | `<Yes / No>` | Reusable | Butuh desain awal | `<dipakai / tidak>` |
| Data-driven | `<Yes / No>` | Banyak data, script sedikit | Butuh data rapi | `<dipakai / tidak>` |
| Keyword-driven | `<Yes / No>` | Mudah dibaca non-teknis | Overhead | `<dipakai / tidak>` |
| Hybrid | `<Yes / No>` | Fleksibel | Lebih kompleks | `<dipakai / tidak>` |

Rekomendasi sementara: **hybrid modular + data-driven**.

## 3. Technique options

### 3.1 Test case prioritization

- Risiko: `<risiko utama>`
- Prioritas: `P1` critical flow, `P2` regression utama, `P3` edge case, `P4` low risk.
- Alasan: `<alasan>`.
- Object: `<Frontend / Backend / API>`.

### 3.2 Data-driven testing

- Data source: `<CSV / JSON / fixture / Postman data file>`.
- Object: Frontend form, backend validasi, API payload.
- Contoh: `pytest.mark.parametrize`, Playwright parameterized test, Postman data file.
- Alasan: `<alasan>`.

### 3.3 BDD

- Format: `Given–When–Then`.
- Kandidat flow: `<alur>`.
- Alasan: `<alasan>`.
- Catatan: BDD opsional bila waktu terbatas.

### 3.4 Continuous testing

- CI: GitHub Actions.
- Trigger: `push` ke `main`, pull request, jadwal harian.
- Suite: unit + integration + API smoke + frontend smoke.
- Alasan: `<alasan>`.

## 4. Suitability analysis

| Faktor | Kondisi proyek | Implikasi | Skor |
|---|---|---|---|
| Project requirements | `<kondisi>` | `<implikasi>` | `<1-5>` |
| Team expertise | `<kondisi>` | `<implikasi>` | `<1-5>` |
| Budget | `<kondisi>` | `<implikasi>` | `<1-5>` |
| Integration & compatibility | `<kondisi>` | `<implikasi>` | `<1-5>` |
| Reporting | `<kondisi>` | `<implikasi>` | `<1-5>` |
| Community & support | `<kondisi>` | `<implikasi>` | `<1-5>` |

## 5. Per-object automation approach

| Object | Technique | Tool | Alasan |
|---|---|---|---|
| Frontend | Data-driven + Page Object Model | Playwright | E2E stabil, cross-browser |
| Backend | Data-driven + unit/integration | pytest / vitest / jest | Sesuai bahasa SUT |
| API | Data-driven + collection run | Postman + Newman | Kontrak API jelas, mudah di CI |

## 6. Automation risks

| Risk | Impact | Mitigation |
|---|---|---|
| Test flaky | Hasil tidak dipercaya | Tunggu selector stabil, retry terkontrol |
| Data test tidak konsisten | False negative | Seed/reset data sebelum run |
| Maintenance tinggi | Waktu habis | Page Object Model dan helper |
| Environment tidak stabil | Test blocked | Smoke check environment sebelum run |

## 7. Keputusan

- Teknik utama: `<data-driven / BDD / hybrid>`.
- Alasan: `<justifikasi>`.
- Teknik yang ditolak: `<teknik>` karena `<alasan>`.
- Catat keputusan final di `Docs/DECISIONS.md`.

## 8. Kontribusi anggota

| Nama | NIM | Bagian | Evidence |
|---|---|---|---|
| `<Nama 1>` | `<NIM>` | Candidate analysis | `<link>` |
| `<Nama 2>` | `<NIM>` | Framework style | `<link>` |
| `<Nama 3>` | `<NIM>` | Data-driven / BDD | `<link>` |
| `<Nama 4>` | `<NIM>` | CI & suitability | `<link>` |

## 9. Referensi

- `Docs/SOAL.md` §5.3
- `Docs/TESTING-PRINCIPLES.md` §9
- ISTQB CTFL v4.0
