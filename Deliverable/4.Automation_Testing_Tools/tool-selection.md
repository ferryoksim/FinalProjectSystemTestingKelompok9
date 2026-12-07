# Automation Tool Selection

> **Deliverable:** 4
> **Status:** TEMPLATE
> **Owner:** `<Nama / NIM>`

Dokumen ini menjelaskan pemilihan tool automation untuk Frontend, Backend, API, dan CI.

## 1. Requirements

| Requirement | Detail | Priority |
|---|---|---|
| Frontend E2E | Browser automation untuk alur pengguna | Must |
| Frontend unit | Component/unit runner | Should |
| Backend test | Unit dan integration test sesuai bahasa SUT | Must |
| API test | Collection, environment, CLI/CI | Must |
| CI integration | Bisa dijalankan otomatis | Should |
| Reporting | Hasil run mudah dibaca dan diekspor | Should |
| Budget | Gratis / open source | Must |
| Team expertise | Dapat dipelajari dalam waktu proyek | Must |

## 2. Tool comparison

### 2.1 Frontend

| Criteria | Playwright | Selenium | Cypress | Katalon |
|---|---|---|---|---|
| Browser support | Chromium, Firefox, WebKit | Banyak browser | Chromium-family | Banyak browser |
| Setup | `<mudah / sedang / sulit>` | `<...>` | `<...>` | `<...>` |
| Auto-wait | Ya | Tidak langsung | Ya | Ya |
| CI support | Baik | Baik | Baik | Baik |
| Reporting | HTML report | Tergantung setup | Baik | Baik |
| Budget | Open source | Open source | Open source | Freemium |
| Team fit | `<skor 1-5>` | `<skor>` | `<skor>` | `<skor>` |

### 2.2 Backend

| Criteria | pytest | Vitest | Jest |
|---|---|---|---|
| Bahasa | Python | JS/TS | JS/TS |
| Unit test | Ya | Ya | Ya |
| Integration test | Ya | Ya | Ya |
| Fixture/mocking | Kuat | Baik | Baik |
| Reporting | Baik | Baik | Baik |
| Team fit | `<skor 1-5>` | `<skor>` | `<skor>` |

### 2.3 API

| Criteria | Postman + Newman | REST Assured | Supertest |
|---|---|---|---|
| Collection UI | Ya | Tidak | Tidak |
| CLI/CI | Ya | Ya | Ya |
| Environment | Ya | Manual | Manual |
| Reporting | Baik | Baik | Baik |
| Team fit | `<skor 1-5>` | `<skor>` | `<skor>` |

## 3. Scoring matrix

Bobot: requirements `30%`, team expertise `20%`, budget `15%`, integration/CI `15%`, reporting `10%`, community/support `10%`.

| Tool | Requirements | Expertise | Budget | CI | Reporting | Community | Weighted score |
|---|---:|---:|---:|---:|---:|---:|---:|
| `<tool>` | `<1-5>` | `<1-5>` | `<1-5>` | `<1-5>` | `<1-5>` | `<1-5>` | `<score>` |

## 4. Decision

| Layer | Chosen tool | Justification |
|---|---|---|
| Frontend E2E | `<tool>` | `<alasan>` |
| Frontend unit | `<tool>` | `<alasan>` |
| Backend | `<tool>` | `<alasan>` |
| API | `<tool>` | `<alasan>` |
| CI | `<tool>` | `<alasan>` |

## 5. Rejected options

| Tool | Reason rejected |
|---|---|
| `<tool>` | `<alasan>` |

## 6. Risks and mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| Tool learning curve | `<dampak>` | `<mitigasi>` |
| Flaky test | `<dampak>` | `<mitigasi>` |
| CI quota | `<dampak>` | `<mitigasi>` |
| Environment dependency | `<dampak>` | `<mitigasi>` |

## 7. References

- `Docs/SOAL.md` §5.3
- `Docs/TESTING-PRINCIPLES.md` §9
- Dokumentasi resmi tool yang dipilih
