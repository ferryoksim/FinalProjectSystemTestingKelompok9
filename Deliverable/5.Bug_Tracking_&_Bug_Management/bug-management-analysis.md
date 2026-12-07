# Bug Tracking & Bug Management Analysis

> **Deliverable:** 5
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

Dokumen ini menganalisis proses bug tracking kelompok dan menghubungkannya dengan empat isu bug-tracking dari materi kelas. Setiap isu wajib memakai kasus nyata dari tracker kelompok sendiri.

## 1. Bug tracking workflow

| Stage | Definition | Owner | Evidence |
|---|---|---|---|
| Reported | Bug baru dicatat | `<slug>` | `<link>` |
| Opened | Bug diverifikasi dan diterima | `<slug>` | `<link>` |
| Assigned | Bug ditugaskan | `<slug>` | `<link>` |
| Fixed | Perbaikan dilakukan | `<slug>` | `<link>` |
| Closed | Retest pass | `<slug>` | `<link>` |
| Rejected | Bukan bug / duplikat / tidak bisa direproduksi | `<slug>` | `<link>` |
| Deferred | Ditunda dengan alasan | `<slug>` | `<link>` |
| Reopened | Masih terjadi setelah fix | `<slug>` | `<link>` |

## 2. Anomaly vs bug

Sebelum melaporkan bug, kelompok harus memastikan apakah penyebabnya:

- **SUT bug** — kesalahan pada sistem yang diuji.
- **Test bug** — kesalahan pada script, data, environment, atau ekspektasi tester.

| Tanggal | Anomaly | Diduga penyebab | Verifikasi | Keputusan | Evidence |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<anomaly>` | `<SUT / test>` | `<langkah verifikasi>` | `<bug / test bug / bukan bug>` | `<link>` |

## 3. Bug report quality

Setiap bug report minimal memuat:

| Field | Wajib? | Contoh |
|---|---|---|
| ID | Yes | `BUG-001` |
| Title / summary | Yes | `<ringkasan dampak pengguna>` |
| Date & tester | Yes | `<YYYY-MM-DD / slug>` |
| Severity | Yes | `<1-5>` |
| Priority | Yes | `<1-5>` |
| Where found | Yes | `<object / level / environment>` |
| Steps to reproduce | Yes | `<langkah presisi>` |
| Reproduction rate | Yes | `<3/3>` |
| Expected vs actual | Yes | `<expected / actual>` |
| Isolation | Yes | `<variasi yang diuji>` |
| State | Yes | `<Open / Fixed / Closed>` |
| Affected areas | Yes | `<area>` |
| References | Yes | `<test case / spec>` |
| Evidence | Yes | `<screenshot / video / log>` |

## 4. Four bug-tracking issues

### 4.1 Politics and misuse of bug data

- **Meaning:** data bug bisa memalukan orang dan disalahgunakan dalam lingkungan sosial.
- **Real case:** `<kasus nyata dari tracker>`
- **Evidence:** `<link>`
- **Analysis:** `<analisis>`
- **Improvement:** `<perbaikan proses>`

### 4.2 Don't fail to build trust

- **Meaning:** quality report, open mind, severity/priority yang konservatif.
- **Real case:** `<kasus nyata dari tracker>`
- **Evidence:** `<link>`
- **Analysis:** `<analisis>`
- **Improvement:** `<perbaikan proses>`

### 4.3 Don't be a backseat driver

- **Meaning:** tester melaporkan, melacak, retest, dan merangkum; keputusan fix ada di pihak lain.
- **Real case:** `<kasus nyata dari tracker>`
- **Evidence:** `<link>`
- **Analysis:** `<analisis>`
- **Improvement:** `<perbaikan proses>`

### 4.4 Don't make individuals look bad

- **Meaning:** tidak membuat report yang meranking atau menyalahkan individu.
- **Real case:** `<kasus nyata dari tracker>`
- **Evidence:** `<link>`
- **Analysis:** `<analisis>`
- **Improvement:** `<perbaikan proses>`

## 5. Bug metrics

| Metric | Definition | Value | Notes |
|---|---|---:|---|
| Total bugs | Semua bug yang dilaporkan | `<n>` | |
| Open bugs | Belum closed | `<n>` | |
| Fixed bugs | Sudah fixed | `<n>` | |
| Rejected bugs | Ditolak | `<n>` | |
| Reopen rate | Reopened / fixed | `<n>` | |
| Bugs by severity | S1–S5 | `<n>` | |
| Bugs by object | FE / BE / API | `<n>` | |
| Test bugs | Kesalahan tester | `<n>` | |

## 6. Root cause categories

| Category | Count | Example | Process improvement |
|---|---:|---|---|
| Requirement ambiguity | `<n>` | `<contoh>` | `<perbaikan>` |
| Validation logic | `<n>` | `<contoh>` | `<perbaikan>` |
| Integration/interface | `<n>` | `<contoh>` | `<perbaikan>` |
| Test script/data | `<n>` | `<contoh>` | `<perbaikan>` |
| Environment | `<n>` | `<contoh>` | `<perbaikan>` |

## 7. Sticky wickets

| Situation | Case | Decision | Rationale |
|---|---|---|---|
| Bug or feature? | `<kasus>` | `<bug / feature>` | `<alasan>` |
| Irreproducible bug | `<kasus>` | `<langkah>` | `<alasan>` |
| Deferring trivia | `<kasus>` | `<defer / fix>` | `<alasan>` |
| Test escape | `<kasus>` | `<analisis>` | `<alasan>` |

## 8. Lessons learned

- `<pelajaran 1>`
- `<pelajaran 2>`
- `<pelajaran 3>`

## 9. Kontribusi anggota

| Nama | NIM | Bagian | Evidence |
|---|---|---|---|
| `<Nama 1>` | `<NIM>` | Setup tracker | `<link>` |
| `<Nama 2>` | `<NIM>` | Bug report quality | `<link>` |
| `<Nama 3>` | `<NIM>` | Four issues analysis | `<link>` |
| `<Nama 4>` | `<NIM>` | Metrics & lessons | `<link>` |

## 10. Referensi

- `Docs/SOAL.md` §5.4
- `Docs/TESTING-PRINCIPLES.md` §11
- ISTQB CTFL v4.0, defect management
