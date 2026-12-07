# Traceability Matrix

> **Status:** TEMPLATE. Isi setelah scenario dan script dibuat.

Tujuan: memastikan setiap test case bisa dilacak dari test basis sampai hasil dan bug.

`test basis → test condition → test case → script → result → bug`

## 1. Matrix

| Basis ID | Test basis | Test condition | Test case ID | Object | Level | Technique | Script path | Result | Bug ID | Owner |
|---|---|---|---|---|---|---|---|---|---|---|
| `<REQ-001>` | `<requirement / user story / API spec>` | `<kondisi yang diuji>` | `TC-FE-U-M1-01` | Frontend | Unit | `<EP / BVA / ...>` | `<Src/frontend/...>` | `Not run` | `-` | `m1` |
| `<REQ-002>` | `<...>` | `<...>` | `TC-BE-I-M2-01` | Backend | Integration | `<...>` | `<Src/backend/...>` | `Not run` | `-` | `m2` |
| `<REQ-003>` | `<...>` | `<...>` | `TC-API-S-M3-01` | API | System | `<...>` | `<Src/api/...>` | `Not run` | `-` | `m3` |

> Baris di atas adalah contoh format. Ganti dengan data asli dan jangan menulis `Pass` sebelum test benar-benar dijalankan.

## 2. Result values

- `Not run` — belum dieksekusi.
- `Pass` — hasil sesuai expected.
- `Fail` — hasil tidak sesuai expected; wajib punya bug ID.
- `Blocked` — tidak bisa dieksekusi karena dependency/environment.
- `Skipped` — sengaja dilewati; tulis alasannya di catatan.

## 3. Coverage summary

| Object | Planned | Written | Executed | Passed | Failed | Blocked | Bugs |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frontend | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` |
| Backend | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` |
| API | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` |
| **Total** | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` |

## 4. Bug references

| Bug ID | Test case ID | Summary | Severity | Priority | Status | Tracker link |
|---|---|---|---|---|---|---|
| `<BUG-001>` | `<TC-...>` | `<ringkasan>` | `<1-5>` | `<1-5>` | `<Open / Fixed / Closed>` | `<link>` |

## 5. Rules

- Satu test case boleh menguji lebih dari satu condition, tetapi harus tetap punya satu ID unik.
- Setiap `Fail` wajib punya bug ID atau catatan kenapa belum dilaporkan.
- Setiap bug harus menunjuk ke minimal satu test case.
- Update matrix setiap kali scenario, script, atau hasil berubah.
- Jangan menghapus baris; ubah result dan tambahkan catatan bila perlu.
