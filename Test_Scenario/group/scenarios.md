# Test Scenarios Besar — Kelompok

> **Owner:** `Kelompok 9`
> **Jenis:** Test scenario besar (integration / system / end-to-end level)
> **Kuota:** 5 scenario untuk 1 kelompok

## Daftar Scenario

| ID | Object | Level | Judul | Precondition | Steps | Expected |
|---|---|---|---|---|---|---|
| `TS-B-01` | Frontend | System | `<judul alur end-to-end>` | `<precondition>` | `1. <step>`<br>`2. <step>` | `<expected result>` |
| `TS-B-02` | Backend | Integration | `<judul alur service + database>` | `<precondition>` | `1. <step>`<br>`2. <step>` | `<expected result>` |
| `TS-B-03` | API | Integration | `<judul alur API lintas endpoint>` | `<precondition>` | `1. <step>`<br>`2. <step>` | `<expected result>` |
| `TS-B-04` | Frontend + Backend | System | `<judul alur end-to-end lintas layer>` | `<precondition>` | `1. <step>`<br>`2. <step>` | `<expected result>` |
| `TS-B-05` | Frontend + API | System | `<judul alur end-to-end lintas layer>` | `<precondition>` | `1. <step>`<br>`2. <step>` | `<expected result>` |

## Checklist

- [ ] 5 scenario besar terisi.
- [ ] Mencakup minimal satu alur end-to-end yang melibatkan lebih dari satu layer.
- [ ] ID unik dan memakai prefix `TS-B`.
- [ ] Hasil eksekusi dicatat di `report.md`.
