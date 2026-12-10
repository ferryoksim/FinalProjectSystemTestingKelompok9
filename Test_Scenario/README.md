# Test Scenario — Index

Struktur simpel: setiap anggota punya folder sendiri berisi `scenarios.md` (daftar scenario yang mau dites) dan `report.md` (hasil eksekusi). Scenario besar kelompok ada di `group/`, dan laporan mingguan ada di `weekly-progress/`.

## 1. Struktur

```
Test_Scenario/
├─ README.md
├─ Ferry Oksim Samanatatta/  scenarios.md + report.md
├─ Brayn Kusuma Atmaja/      scenarios.md + report.md
├─ Charlie Yen/              scenarios.md + report.md
├─ Andy Yong Sudarso/        scenarios.md + report.md
├─ group/ scenarios.md + report.md
└─ weekly-progress/
   ├─ week-01.md
   ├─ week-02.md
   └─ week-03.md
```

## 2. Status Scenario Kecil (5 per anggota = 20)

| Member | Object | File | Status |
|---|---|---|---|
| `m1` | Frontend / Backend / API | `Ferry Oksim Samanatatta/scenarios.md` | TBD |
| `m2` | Frontend / Backend / API | `Brayn Kusuma Atmaja/scenarios.md` | TBD |
| `m3` | Frontend / Backend / API | `Charlie Yen/scenarios.md` | TBD |
| `m4` | Frontend / Backend / API | `Andy Yong Sudarso/scenarios.md` | TBD |

## 3. Status Scenario Besar (5 per kelompok)

| Kelompok | File | Status |
|---|---|---|
| `Kelompok 9` | `group/scenarios.md` | TBD |

## 4. Weekly Progress

| Minggu | File | Status |
|---|---|---|
| Week 01 | `weekly-progress/week-01.md` | TBD |
| Week 02 | `weekly-progress/week-02.md` | TBD |
| Week 03 | `weekly-progress/week-03.md` | TBD |

## 5. Aturan

- ID scenario kecil: `TS-S-<SLUG>-<NN>` (contoh `TS-S-M1-01`).
- ID scenario besar: `TS-B-<NN>` (contoh `TS-B-01`).
- Bukti (screenshot/log) cukup ditulis sebagai nama file/path di kolom Evidence pada `report.md`.
- Hasil eksekusi hanya dicatat kalau benar-benar dijalankan. Jangan fabrikasi.
