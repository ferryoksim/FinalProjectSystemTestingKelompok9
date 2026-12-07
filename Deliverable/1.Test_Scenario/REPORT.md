# Deliverable 1 — Test Scenario Report

> **Due:** Session 5
> **Rubric:** Criterion 1 — Full analysis and example test scenarios covering each test level (20%, LO 1, LO 2)
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

## 1. Ringkasan

Deliverable ini berisi analisis test level, test type, dan contoh test scenario untuk Frontend, Backend, dan API pada SUT `<nama SUT>`.

## 2. Kontributor

| Nama | NIM | Bagian yang dikerjakan | Evidence |
|---|---|---|---|
| `<Nama 1>` | `<NIM>` | Frontend + Backend + API (5 scenario/object) | `scenarios/m1.md` |
| `<Nama 2>` | `<NIM>` | Frontend + Backend + API (5 scenario/object) | `scenarios/m2.md` |
| `<Nama 3>` | `<NIM>` | Frontend + Backend + API (5 scenario/object) | `scenarios/m3.md` |
| `<Nama 4>` | `<NIM>` | Frontend + Backend + API (5 scenario/object) | `scenarios/m4.md` |

## 3. Scope

| Object | In scope | Out of scope |
|---|---|---|
| Frontend | `<fitur / halaman / alur>` | `<di luar scope>` |
| Backend | `<service / module>` | `<di luar scope>` |
| API | `<endpoint / collection>` | `<di luar scope>` |

## 4. Test level summary

| Level | Frontend | Backend | API | Output |
|---|---|---|---|---|
| Unit | Component/unit test | Unit test | `<not applicable>` | `scenarios/*.md` |
| Integration | `<planned>` | Integration test + database | API + service/database | `scenarios/*.md` |
| System | Playwright E2E | `<planned>` | End-to-end API flow | `scenarios/*.md` |
| Acceptance | Contoh alur pengguna | `<planned>` | Contoh alur bisnis | `scenarios/*.md` |

Detail analisis ada di `test-levels-analysis.md`.

## 5. Scenario index

| Member | File | Frontend | Backend | API | Acceptance example | Status |
|---|---|---:|---:|---:|---:|---|
| `m1` | `scenarios/m1.md` | 5 | 5 | 5 | 1 | TBD |
| `m2` | `scenarios/m2.md` | 5 | 5 | 5 | 1 | TBD |
| `m3` | `scenarios/m3.md` | 5 | 5 | 5 | 1 | TBD |
| `m4` | `scenarios/m4.md` | 5 | 5 | 5 | 1 | TBD |
| **Total** | | **20** | **20** | **20** | **4** | |

> Acceptance example tidak dihitung dalam kuota 5 scenario per object.

## 6. Coverage summary

| Object | Planned | Written | Reviewed | Notes |
|---|---:|---:|---:|---|
| Frontend | 20 | `<n>` | `<n>` | `<catatan>` |
| Backend | 20 | `<n>` | `<n>` | `<catatan>` |
| API | 20 | `<n>` | `<n>` | `<catatan>` |

## 7. Evidence

- `Deliverable/1.Test_Scenario/evidence/`
- Link commit: `<link>`
- Link PR review: `<link>`

## 8. Status & next steps

- [ ] Semua anggota mengisi 5 scenario per object.
- [ ] Scenario direview anggota lain.
- [ ] Scenario dipindahkan ke `Docs/TRACEABILITY-MATRIX.md`.
- [ ] Test level dan type dicek terhadap `Docs/TESTING-PRINCIPLES.md`.
- [ ] Evidence dan link commit dicatat.

## 9. Referensi

- `Docs/SOAL.md` §5.1 dan §7
- `Docs/TESTING-PRINCIPLES.md` §4–§7
- `Docs/TEST-LEVEL-MATRIX.md`
- `Docs/TRACEABILITY-MATRIX.md`
