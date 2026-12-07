# Environment

> **Jangan pernah menulis password, token, API key, atau kredensial asli di file ini.**

## 1. System under test (SUT)

| Item | Value |
|---|---|
| Nama SUT | `<nama>` |
| Deskripsi | `<deskripsi singkat>` |
| Versi / commit | `<version / commit hash>` |
| URL frontend | `<URL>` |
| Base URL API | `<URL>` |
| Repository SUT | `<link>` |
| Cara menjalankan | `<docker compose up / npm run dev / ...>` |
| Status | `<Ready / Not ready>` |

## 2. Tooling

| Layer | Tool | Version | Install command | Config path |
|---|---|---|---|---|
| Frontend E2E | Playwright | `<version>` | `<command>` | `Src/frontend/playwright.config.ts` |
| Frontend unit | `<Vitest / Jest / TBD>` | `<version>` | `<command>` | `<path>` |
| Backend | `<pytest / vitest / jest>` | `<version>` | `<command>` | `Src/backend/...` |
| API | Postman | `<version>` | `<link>` | `Src/api/collections/` |
| API CLI | Newman | `<version>` | `<command>` | `Src/api/` |
| CI | GitHub Actions | N/A | N/A | `.github/workflows/ci.yml` |
| Bug tracker | `<GitHub Issues / Jira / Trello>` | N/A | N/A | `<link>` |

## 3. Test accounts

Jangan tulis password. Simpan kredensial di password manager atau `.env` lokal.

| Role | Username / email | Source | Notes |
|---|---|---|---|
| `<admin>` | `<username>` | `<seed / manual>` | `<notes>` |
| `<user>` | `<username>` | `<seed / manual>` | `<notes>` |

## 4. Setup steps

1. Clone repository.
2. Salin `.env.example` menjadi `.env` dan isi nilai lokal.
3. Jalankan SUT: `<command>`.
4. Install dependency frontend: `<command>`.
5. Install dependency backend: `<command>`.
6. Import Postman collection dan environment.
7. Jalankan smoke test: `<command>`.

## 5. Run commands

| Purpose | Command |
|---|---|
| Frontend E2E | `<command>` |
| Frontend unit | `<command>` |
| Backend unit | `<command>` |
| Backend integration | `<command>` |
| API collection | `<command>` |
| API via Newman | `<command>` |
| Semua test | `<command>` |

## 6. Browser / runtime matrix

| Browser / runtime | Version | Supported? | Notes |
|---|---|---|---|
| Chromium | `<version>` | `<Yes / No>` | `<notes>` |
| Firefox | `<version>` | `<Yes / No>` | `<notes>` |
| WebKit | `<version>` | `<Yes / No>` | `<notes>` |

## 7. Evidence

- Screenshot environment: `<path / link>`
- Commit SUT yang dipakai: `<commit>`
- Tanggal verifikasi environment: `<YYYY-MM-DD>`
- Verifier: `<nama / NIM>`

## 8. Troubleshooting log

| Date | Problem | Cause | Fix | Owner |
|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<masalah>` | `<penyebab>` | `<solusi>` | `<slug>` |
