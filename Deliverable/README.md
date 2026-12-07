# Deliverable Index

Folder ini berisi artifact penilaian. Setiap subfolder punya `REPORT.md` sebagai dokumen utama dan `evidence/` untuk bukti hasil kerja.

## 1. Deliverables

| Folder | Due | Rubric criterion | Main report | Status |
|---|---|---|---|---|
| `0.Project_Setup/` | Sebelum D1 | Internal / progress awal | `REPORT.md` | TBD |
| `1.Test_Scenario/` | S5 | Criterion 1 — test levels & scenarios (20%) | `REPORT.md` | TBD |
| `2.Test_Technique/` | S7 | Criterion 2 — test techniques (20%) | `REPORT.md` | TBD |
| `3.Automation_Testing_Techniques/` | S9 | Criterion 3 — automation technique (20%) | `REPORT.md` | TBD |
| `4.Automation_Testing_Tools/` | S11 | Criterion 3 — tool execution & evidence (20%) | `REPORT.md` | TBD |
| `5.Bug_Tracking_&_Bug_Management/` | S11 | Criterion 4 — bug management (20%) | `REPORT.md` | TBD |
| `6.Summary_Report/` | S13 | Criterion 5 — pilot rollout case study (20%) | `REPORT.md` | TBD |

## 2. Rules

- Setiap `REPORT.md` wajib punya section **Kontributor**.
- Setiap artifact harus punya owner di `Docs/CONTRIBUTIONS.md`.
- Test case ID memakai format `TC-<OBJECT>-<LEVEL>-<SLUG>-<NN>`.
- Evidence hanya berisi hasil eksekusi nyata. Jangan memfabrikasi screenshot, video, atau report.
- File generated (mis. `playwright-report/`, `test-results/`, coverage mentah) tidak perlu di-commit; simpan evidence terkurasi di folder `evidence/`.
- Jangan menaruh kredensial asli di folder ini.

## 3. Naming references

- Test case: `TC-FE-U-M1-01`
- Evidence: `YYYYMMDD-TC-FE-U-M1-01-m1.png`
- Report: `REPORT.md`
- Supporting analysis: `<topik>-analysis.md`
- Per-member scenario: `scenarios/<slug>.md`
