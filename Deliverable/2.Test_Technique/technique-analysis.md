# Test Technique Analysis

> **Deliverable:** 2
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

Dokumen ini menganalisis teknik testing yang applicable untuk SUT `<nama SUT>`, lengkap dengan justifikasi dan contoh penerapan.

## 1. Selection criteria

Setiap teknik dinilai terhadap enam faktor berikut:

| Faktor | Kondisi proyek | Implikasi |
|---|---|---|
| Type of system | `<deskripsi>` | `<implikasi>` |
| Complexity | `<rendah / sedang / tinggi>` | `<implikasi>` |
| Regulations | `<ada / tidak ada>` | `<implikasi>` |
| Customer / contract requirements | `<ada / tidak ada>` | `<implikasi>` |
| Risk level and type | `<risiko utama>` | `<implikasi>` |
| Test objectives | `<tujuan>` | `<implikasi>` |

## 2. Technique catalog

| Technique | Category | Applicable object | Level | Owner | Justifikasi |
|---|---|---|---|---|---|
| Equivalence partitioning | Black-box | Frontend, Backend, API | Unit, integration | `<slug>` | `<alasan>` |
| Boundary value analysis | Black-box | Frontend, Backend, API | Unit, integration | `<slug>` | `<alasan>` |
| Decision table | Black-box | Backend, API | Unit, integration | `<slug>` | `<alasan>` |
| State transition | Black-box | Frontend, Backend, API | Integration, system | `<slug>` | `<alasan>` |
| Use case | Black-box | Frontend, API | System, acceptance | `<slug>` | `<alasan>` |
| Statement / branch coverage | White-box | Backend, frontend component | Unit | `<slug>` | `<alasan>` |
| Error guessing | Experience-based | Semua | System | `<slug>` | `<alasan>` |
| Exploratory testing | Experience-based | Frontend | System | `<slug>` | `<alasan>` |
| Checklist-based testing | Experience-based | Semua | System | `<slug>` | `<alasan>` |

## 3. Per-object analysis

### 3.1 Frontend

| Technique | Contoh penerapan | Alasan |
|---|---|---|
| EP / BVA | Validasi field form: kosong, min, max, di luar batas | Input UI mudah dipartisi |
| Decision table | Kombinasi role + status + aksi tombol | Banyak aturan UI bergantung kombinasi kondisi |
| State transition | Alur multi-step (keranjang → checkout → pembayaran) | UI punya state yang harus diuji |
| Use case | Login, search, checkout end-to-end | Memvalidasi alur pengguna nyata |

### 3.2 Backend

| Technique | Contoh penerapan | Alasan |
|---|---|---|
| EP / BVA | Validasi angka, tanggal, string length | Logika bisnis punya batas input |
| Decision table | Aturan diskon, approval, perhitungan status | Cocok untuk business rule kompleks |
| State transition | Perubahan status entity (draft → submitted → approved) | Banyak entity punya lifecycle |
| White-box | Coverage fungsi kritis | Mengukur seberapa dalam logika diuji |

### 3.3 API

| Technique | Contoh penerapan | Alasan |
|---|---|---|
| EP / BVA | Payload valid/invalid, boundary field | Kontrak API berbasis schema |
| Decision table | Kombinasi parameter dan expected status code | Banyak endpoint punya aturan validasi |
| State transition | Urutan request yang mengubah resource | Menguji integrasi dan konsistensi state |
| Use case | Alur login → create → read → delete | Memvalidasi alur bisnis end-to-end |
| Error guessing | Missing auth, wrong content-type, duplicate request | Menemukan error handling yang lemah |

## 4. Technique selection matrix

| Technique | Frontend | Backend | API | Alasan utama |
|---|---|---|---|---|
| EP | Yes | Yes | Yes | Input dapat dipartisi |
| BVA | Yes | Yes | Yes | Banyak batas numerik/string |
| Decision table | Yes | Yes | Yes | Business rule kombinasi |
| State transition | Yes | Yes | Yes | Ada lifecycle/status |
| Use case | Yes | `<optional>` | Yes | Alur pengguna dan API |
| White-box | Component | Yes | `<not applicable>` | Mengukur coverage kode |
| Experience-based | Yes | Yes | Yes | Menemukan edge case |

## 5. Contoh penerapan

### Contoh EP / BVA

- Field: `<nama field>`
- Partition valid: `<range / format>`
- Partition invalid: `<range / format>`
- Boundary: `<min-1, min, max, max+1>`
- Test case terkait: `<TC-ID>`

### Contoh decision table

| Condition 1 | Condition 2 | Condition 3 | Expected action | Test case |
|---|---|---|---|---|
| `<Y / N>` | `<Y / N>` | `<Y / N>` | `<action>` | `<TC-ID>` |

### Contoh state transition

| Current state | Event | Next state | Invalid transition? | Test case |
|---|---|---|---|---|
| `<state>` | `<event>` | `<state>` | `<Yes / No>` | `<TC-ID>` |

## 6. Traceability

Setiap teknik harus terhubung ke scenario dan script:

`technique → test condition → test case → script → result`

Gunakan `Docs/TRACEABILITY-MATRIX.md` sebagai master.

## 7. Kontribusi anggota

| Nama | NIM | Bagian | Evidence |
|---|---|---|---|
| `<Nama 1>` | `<NIM>` | Frontend analysis | `<link>` |
| `<Nama 2>` | `<NIM>` | Backend analysis | `<link>` |
| `<Nama 3>` | `<NIM>` | API analysis | `<link>` |
| `<Nama 4>` | `<NIM>` | Justifikasi & review | `<link>` |

## 8. Referensi

- `Docs/SOAL.md` §5.2
- `Docs/TESTING-PRINCIPLES.md` §7
- ISTQB CTFL v4.0, section test techniques
