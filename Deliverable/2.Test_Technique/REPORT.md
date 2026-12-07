# Deliverable 2 — Test Technique Report

> **Due:** Session 7
> **Rubric:** Criterion 2 — Selection and justification of test techniques for the case study (20%, LO 2, LO 3)
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

## 1. Ringkasan

Deliverable ini menjelaskan teknik testing yang dipilih untuk SUT `<nama SUT>`, alasan pemilihannya, dan penerapannya pada Frontend, Backend, serta API.

## 2. Kontributor

| Nama | NIM | Bagian yang dikerjakan | Evidence |
|---|---|---|---|
| `<Nama 1>` | `<NIM>` | Analisis teknik Frontend | `<commit / file>` |
| `<Nama 2>` | `<NIM>` | Analisis teknik Backend | `<commit / file>` |
| `<Nama 3>` | `<NIM>` | Analisis teknik API | `<commit / file>` |
| `<Nama 4>` | `<NIM>` | Justifikasi & konsistensi | `<commit / file>` |

## 3. Teknik yang dipilih

| Technique | Type | Object | Level | Owner | Alasan singkat |
|---|---|---|---|---|---|
| Equivalence partitioning | Black-box | Frontend, Backend, API | Unit, integration | `<slug>` | `<alasan>` |
| Boundary value analysis | Black-box | Frontend, Backend, API | Unit, integration | `<slug>` | `<alasan>` |
| Decision table | Black-box | Backend, API | Unit, integration | `<slug>` | `<alasan>` |
| State transition | Black-box | Frontend, Backend, API | Integration, system | `<slug>` | `<alasan>` |
| Use case | Black-box | Frontend, API | System, acceptance | `<slug>` | `<alasan>` |
| Experience-based | Experience | Semua | System | `<slug>` | `<alasan>` |
| White-box | Structure-based | Backend, frontend component | Unit | `<slug>` | `<alasan>` |

Detail ada di `technique-analysis.md`.

## 4. Ringkasan justifikasi

- **Type of system:** `<deskripsi SUT>`
- **Complexity:** `<rendah / sedang / tinggi>`
- **Regulations:** `<ada / tidak ada>`
- **Customer / contract requirements:** `<ada / tidak ada>`
- **Risk level and type:** `<risiko utama>`
- **Test objectives:** `<tujuan utama>`

## 5. Evidence

- `Deliverable/2.Test_Technique/evidence/`
- Link commit: `<link>`
- Link PR review: `<link>`

## 6. Status & next steps

- [ ] Setiap teknik punya justifikasi terhadap enam faktor pemilihan.
- [ ] Setiap teknik dipetakan ke object dan level.
- [ ] Contoh penerapan teknik tersedia.
- [ ] Teknik sudah direview anggota lain.
- [ ] Teknik dicatat di `Docs/DECISIONS.md` bila menjadi keputusan final.

## 7. Referensi

- `Docs/SOAL.md` §5.2
- `Docs/TESTING-PRINCIPLES.md` §7
- ISTQB CTFL v4.0
