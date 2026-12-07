# Test Levels & Test Types Analysis

> **Deliverable:** 1
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

Dokumen ini menganalisis setiap test level untuk Frontend, Backend, dan API pada SUT `<nama SUT>`. Setiap level dijelaskan dengan objective, test basis, test object, typical defects, approach, responsibility, dan environment.

## 1. Unit Test

| Aspek | Detail |
|---|---|
| Objective | Memverifikasi fungsi, class, module, atau component secara terisolasi. |
| Test basis | `<code / module design / component spec>` |
| Test object | Backend: `<module / function>`; Frontend: `<component / util>` |
| Typical defects | Wrong logic, data-flow problem, incorrect boundary handling, component state bug. |
| Approach | White-box atau black-box terarah; gunakan `<pytest / vitest / jest>` untuk backend dan `<Vitest / Jest>` untuk frontend component. |
| Responsibility | `<slug>` |
| Environment | `<local>` |
| Contoh scenario | `TC-BE-U-M1-01`, `TC-FE-U-M1-01` |

**Test types yang relevan:** functional, white-box (statement/branch coverage bila tersedia), regression.

## 2. Integration Test

| Aspek | Detail |
|---|---|
| Objective | Memverifikasi interaksi antar component, service, database, atau API. |
| Test basis | `<architecture / API spec / sequence diagram / interface spec>` |
| Test object | Backend + database, API + service, frontend + API. |
| Typical defects | Interface mismatch, wrong data format, timing, communication failure, mapping error. |
| Approach | Integration test dengan database/service nyata atau test double; API collection di Postman/Newman. |
| Responsibility | `<slug>` |
| Environment | `<local / staging>` |
| Contoh scenario | `TC-BE-I-M1-01`, `TC-API-I-M1-01` |

**Test types yang relevan:** functional, black-box, regression.

## 3. System Test

| Aspek | Detail |
|---|---|
| Objective | Memverifikasi seluruh sistem secara end-to-end, termasuk functional dan non-functional dasar. |
| Test basis | `<requirements / user stories / use case / manual>` |
| Test object | Frontend E2E, alur API end-to-end, integrasi frontend–backend–database. |
| Typical defects | Tidak bisa menyelesaikan alur end-to-end, perilaku tidak sesuai dokumentasi, data tidak konsisten. |
| Approach | Playwright untuk UI E2E; Postman/Newman untuk alur API; skenario berdasarkan use case. |
| Responsibility | `<slug>` |
| Environment | `<staging / local full stack>` |
| Contoh scenario | `TC-FE-S-M1-01`, `TC-API-S-M1-01` |

**Test types yang relevan:** functional, black-box, non-functional dasar (usability/performance smoke), regression.

## 4. Acceptance Test

| Aspek | Detail |
|---|---|
| Objective | Memverifikasi kesesuaian dengan kebutuhan pengguna dan proses bisnis. |
| Test basis | `<business process / user needs / acceptance criteria>` |
| Test object | Alur bisnis end-to-end pada sistem. |
| Typical defects | Workflow tidak memenuhi kebutuhan pengguna, business rule salah. |
| Approach | Use case / user story walkthrough; contoh scenario per anggota. |
| Responsibility | `<slug>` |
| Environment | `<staging>` |
| Contoh scenario | `TC-ACC-S-M1-01` |

**Test types yang relevan:** validation, black-box, use case.

## 5. Pemetaan level × object

| Level | Frontend | Backend | API | Justifikasi |
|---|---|---|---|---|
| Unit | Component/unit | Unit test | `<not applicable>` | Unit test API tidak relevan; logika ada di backend |
| Integration | `<planned>` | Service + database | Endpoint + service/database | Menguji batas antar komponen |
| System | E2E Playwright | `<planned>` | End-to-end API flow | Menguji alur nyata dari sudut pengguna |
| Acceptance | Contoh alur pengguna | `<planned>` | Contoh alur bisnis | Memvalidasi fit for use |

## 6. Test types summary

| Type | Level yang berlaku | Contoh |
|---|---|---|
| Functional | Semua level | Login, CRUD, validasi input |
| Non-functional | System / acceptance | Usability smoke, response time dasar |
| Black-box | Unit, integration, system, acceptance | Berbasis spec dan behavior |
| White-box | Unit | Statement/branch coverage |
| Confirmation | Setelah bug fix | Re-run test yang gagal |
| Regression | Semua level | Re-run suite terkait setelah perubahan |

## 7. Catatan analisis

- Setiap level harus punya minimal satu contoh scenario yang bisa dilacak.
- Setiap anggota bertanggung jawab atas 5 scenario per object; distribusi level mengikuti `Docs/TEST-LEVEL-MATRIX.md`.
- Acceptance scenario bersifat tambahan dan tidak mengurangi kuota 5 per object.
- Istilah `defect`, `failure`, `test case`, dan `test scenario` harus konsisten dengan `Docs/TESTING-PRINCIPLES.md`.

## 8. Referensi

- `Docs/SOAL.md` §5.1 dan §7
- `Docs/TESTING-PRINCIPLES.md` §3–§5
- ISTQB CTFL v4.0
