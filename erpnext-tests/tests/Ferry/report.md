# Execution Report Kecil — Anggota 1 (`m1`)

> **Owner:** `<Nama / NIM>`
> **Mengacu ke:** `m1/scenarios.md`
> **Status:** `<Pass / Fail / Blocked / Skipped / Not run>`

## Hasil Eksekusi

| ID | Actual result | Status | Evidence | Bug / Notes |
|---|---|---|---|---|
| `TS-S-M1-01` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M1-02` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M1-03` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M1-04` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M1-05` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |

## Ringkasan

| Total | Pass | Fail | Blocked | Skipped |
|---:|---:|---:|---:|---:|
| 5 | `<n>` | `<n>` | `<n>` | `<n>` |

## Catatan

- `<catatan / kesimpulan>`

---

## Cara Menjalankan Tes (per unit test)

Jalankan dari folder `erpnext-tests` menggunakan pytest di dalam venv. Tanpa flag `--html`, sehingga file evidence tidak berubah.

| Unit test | Perintah |
|---|---|
| TC-F-U1 | `.\venv\Scripts\pytest "tests\Ferry\test_f_u1.py" -v -s` |
| TC-F-U2 | `.\venv\Scripts\pytest "tests\Ferry\test_f-u2.py" -v -s` |
| TC-F-U3 | `.\venv\Scripts\pytest "tests\Ferry\test_f_u3.py" -v -s` |
| TC-F-U4 | `.\venv\Scripts\pytest "tests\Ferry\test_f_u4.py" -v -s` |
| TC-F-U5 | `.\venv\Scripts\pytest "tests\Ferry\test_f_u5.py" -v -s` |

Catatan: `-s` menampilkan baris `[STEP]` dan `[INDICATOR]`. Hapus `-s` jika tidak diperlukan. File U2 bernama `test_f-u2.py` (memakai tanda hubung), sedangkan file lainnya memakai garis bawah. Nama ini dibiarkan sesuai file yang ada.
