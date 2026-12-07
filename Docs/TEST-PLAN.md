# Test Plan

> **Status:** TEMPLATE. Lengkapi sebelum Deliverable 1 dan update bila ada perubahan besar.

## 1. Document control

| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | `<YYYY-MM-DD>` | `<Nama / NIM>` | Initial draft |

## 2. Purpose

Menjelaskan pendekatan testing untuk `<nama SUT / case study>`, termasuk scope, level, object, environment, jadwal, risiko, dan kriteria selesai.

## 3. Scope

### In scope

- Frontend: `<fitur / halaman / alur>`
- Backend: `<service / module / fungsi>`
- API: `<endpoint / collection>`
- Test level: unit, integration, system, dan contoh acceptance.

### Out of scope

- `<contoh: performance testing skala besar>`
- `<contoh: security penetration testing>`
- `<contoh: fitur di luar case study>`

## 4. Test items and test objects

| Test object | Description | Source / path | Version |
|---|---|---|---|
| Frontend | `<deskripsi>` | `<URL / repo / path>` | `<commit / build>` |
| Backend | `<deskripsi>` | `<repo / path>` | `<commit / build>` |
| API | `<deskripsi>` | `<base URL / spec>` | `<version>` |

## 5. Test levels

| Level | Objective | Test basis | Test object | Owner | Environment |
|---|---|---|---|---|---|
| Unit | Memverifikasi fungsi/modul secara terisolasi | `<code / module design>` | Backend, frontend component | `<slug>` | `<local>` |
| Integration | Memverifikasi interaksi antar komponen, API, dan database | `<API spec / architecture>` | Backend, API | `<slug>` | `<local / staging>` |
| System | Memverifikasi alur end-to-end | `<requirements / user stories>` | Frontend, API | `<slug>` | `<staging>` |
| Acceptance | Memverifikasi kesesuaian dengan kebutuhan pengguna | `<business process / user needs>` | System | `<slug>` | `<staging>` |

## 6. Test types

| Type | Applicable? | Where | Notes |
|---|---|---|---|
| Functional | Yes | Semua level | Fokus utama |
| Non-functional | `<Yes / No>` | `<level>` | `<performance / usability / security>` |
| Black-box | Yes | Unit, integration, system, acceptance | Berbasis spec dan behavior |
| White-box | `<Yes / No>` | Unit | Ukur statement/branch coverage bila memungkinkan |
| Confirmation / regression | Yes | Setelah bug fix | Re-run test yang gagal dan test terkait |

## 7. Entry criteria

- [ ] SUT versi `<version>` bisa dijalankan.
- [ ] Environment dan test data siap.
- [ ] Test scenario untuk level yang akan diuji sudah direview.
- [ ] Tool automation terpasang dan bisa dijalankan.
- [ ] Akses akun test tersedia.

## 8. Exit criteria

- [ ] Semua test yang direncanakan untuk milestone sudah dieksekusi atau diberi alasan.
- [ ] Pass rate memenuhi target: `<target>%`.
- [ ] Tidak ada defect `Critical` / `High` yang masih open tanpa persetujuan.
- [ ] Traceability matrix terisi.
- [ ] Evidence tersimpan di folder deliverable.
- [ ] Report deliverable sudah direview anggota lain.

## 9. Roles and responsibilities

| Role | Name | Responsibility |
|---|---|---|
| Coordinator | `<nama>` | Timeline, komunikasi, final review |
| Test designer | `<nama>` | Scenario, technique, traceability |
| Automation lead | `<nama>` | Tool setup, script, CI |
| Bug & evidence | `<nama>` | Bug report, severity/priority, evidence |

## 10. Environment and tools

Detail ada di `Docs/ENVIRONMENT.md`.

- Frontend: Playwright
- Backend: pytest / vitest / jest (pilih sesuai bahasa SUT)
- API: Postman + Newman
- CI: GitHub Actions
- Bug tracker: `<GitHub Issues / Jira / Trello / lain>`

## 11. Test data

| Data set | Purpose | Source | Sensitive? | Reset strategy |
|---|---|---|---|---|
| `<nama>` | `<tujuan>` | `<seed / manual / fixture>` | `<Yes / No>` | `<cara reset>` |

## 12. Schedule

| Session | Deliverable | Milestone | Owner | Status |
|---|---|---|---|---|
| S1 | Setup | Kelompok, SUT, repo | `<slug>` | TBD |
| S5 | D1 | Test levels, types, scenarios | `<slug>` | TBD |
| S7 | D2 | Test techniques | `<slug>` | TBD |
| S9 | D3 | Automation techniques | `<slug>` | TBD |
| S11 | D4 | Tool, execution, report, evidence | `<slug>` | TBD |
| S11 | D5 | Bug management analysis | `<slug>` | TBD |
| S13 | D6 | Pilot rollout case study | `<slug>` | TBD |

## 13. Risks and mitigation

| Risk | Likelihood | Impact | Response | Owner |
|---|---|---|---|---|
| Environment SUT tidak stabil | `<L / M / H>` | `<L / M / H>` | `<mitigasi>` | `<slug>` |
| Anggota tidak sempat menyelesaikan kuota | `<L / M / H>` | `<L / M / H>` | `<mitigasi>` | `<slug>` |
| Test data tidak representatif | `<L / M / H>` | `<L / M / H>` | `<mitigasi>` | `<slug>` |
| Tool automation sulit dikonfigurasi | `<L / M / H>` | `<L / M / H>` | `<mitigasi>` | `<slug>` |

## 14. Metrics

- Test case planned / written / executed / passed / failed / blocked.
- Defects found / fixed / open by severity.
- Coverage: requirement, risk, dan code (bila tersedia).
- Progress terhadap milestone.

## 15. Traceability

Gunakan `Docs/TRACEABILITY-MATRIX.md` untuk menghubungkan:

`test basis → test condition → test case → script → result → bug`

## 16. References

- `Docs/SOAL.md`
- `Docs/TESTING-PRINCIPLES.md`
- ISTQB CTFL v4.0
- ISO/IEC/IEEE 29119-3
