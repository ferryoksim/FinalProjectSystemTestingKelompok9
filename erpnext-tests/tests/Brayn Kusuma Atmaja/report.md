# Execution Report Kecil — Anggota 2 (`m2`)

> **Owner:** `<Nama / NIM>`
> **Mengacu ke:** `m2/scenarios.md`
> **Status:** `<Pass / Fail / Blocked / Skipped / Not run>`

## Hasil Eksekusi

| ID | Actual result | Status | Evidence | Bug / Notes |
|---|---|---|---|---|
| `TS-S-M2-01` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M2-02` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M2-03` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M2-04` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |
| `TS-S-M2-05` | `<actual result>` | Not run | `<nama file screenshot/log>` | `<bug ID / ->` |

## Ringkasan

| Total | Pass | Fail | Blocked | Skipped |
|---:|---:|---:|---:|---:|
| 5 | `<n>` | `<n>` | `<n>` | `<n>` |

## Catatan

- `<catatan / kesimpulan>`

---

## Cara Menjalankan Tes (per unit test)

Jalankan dari folder `erpnext-tests` menggunakan pytest di dalam venv. Tanpa flag `--html`, sehingga file evidence di folder `evidence/` tidak berubah.

| Unit test | Perintah |
|---|---|
| TC-B-U1 | `.\venv\Scripts\pytest "tests\Brayn Kusuma Atmaja\Test Case\test_b_u1.py" -v -s` |
| TC-B-U2 | `.\venv\Scripts\pytest "tests\Brayn Kusuma Atmaja\Test Case\test_b_u2.py" -v -s` |
| TC-B-U3 | `.\venv\Scripts\pytest "tests\Brayn Kusuma Atmaja\Test Case\test_b_u3.py" -v -s` |
| TC-B-U4 | `.\venv\Scripts\pytest "tests\Brayn Kusuma Atmaja\Test Case\test_b_u4.py" -v -s` |
| TC-B-U5 | `.\venv\Scripts\pytest "tests\Brayn Kusuma Atmaja\Test Case\test_b_u5.py" -v -s` |

Catatan: `-s` menampilkan baris `[STEP]` dan `[INDICATOR]`. Hapus `-s` jika tidak diperlukan.
