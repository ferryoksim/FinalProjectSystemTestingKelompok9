# Test Level Matrix

> **Status:** PROPOSED. Distribusi level masih perlu dikonfirmasi. Lihat `BACKLOG.md` `Q-10`.

Tujuan file ini: memastikan setiap test level tercakup, setiap test object teruji, dan setiap anggota punya kontribusi yang jelas.

## 1. Object × level coverage

| Test object | Unit | Integration | System | Acceptance |
|---|---|---|---|---|
| Frontend | Component/unit test | `<planned / not planned>` | Playwright E2E | Contoh alur pengguna |
| Backend | Unit test | Integration test + database | `<planned / not planned>` | `<planned / not planned>` |
| API | `<not applicable / planned>` | API + database/service | End-to-end API flow | Contoh alur bisnis |

## 2. Proposed distribution per member

Target sementara: 5 scenario per test object per anggota.

| Member | FE Unit | FE Integration | FE System | BE Unit | BE Integration | BE System | API Integration | API System | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `m1` | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 3 | 15 |
| `m2` | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 3 | 15 |
| `m3` | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 3 | 15 |
| `m4` | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 3 | 15 |
| **Total** | **8** | **4** | **8** | **8** | **8** | **4** | **8** | **12** | **60** |

Catatan:
- API unit tidak dihitung karena unit test lebih tepat berada di backend.
- Acceptance scenario ditambahkan sebagai contoh, tidak mengurangi kuota 5 per object.
- Jika dosen meminta 5 scenario total per anggota, distribusi ini harus diperkecil.

## 3. Aggregate coverage checklist

- [ ] Unit test dijalankan minimal untuk backend dan frontend component.
- [ ] Integration test dijalankan minimal untuk backend + database dan API.
- [ ] System test dijalankan minimal untuk frontend E2E dan alur API end-to-end.
- [ ] Contoh acceptance scenario tersedia.
- [ ] Setiap anggota punya minimal 5 scenario untuk Frontend.
- [ ] Setiap anggota punya minimal 5 scenario untuk Backend.
- [ ] Setiap anggota punya minimal 5 scenario untuk API.
- [ ] Semua scenario tercatat di `TRACEABILITY-MATRIX.md`.

## 4. Notes per object

### Frontend

- Unit/component test membutuhkan runner tambahan (Vitest/Jest) selain Playwright.
- System test memakai Playwright dengan Page Object Model.
- Test data dan akun test harus tersedia di environment.

### Backend

- Unit test menguji fungsi/modul tanpa dependency eksternal.
- Integration test menguji service dengan database atau dependency lain.
- System test backend hanya dipakai bila ada alur service end-to-end yang relevan.

### API

- Integration test menguji endpoint dengan database/service nyata atau test double.
- System test menguji urutan request end-to-end (mis. login → create → read → delete).
- Gunakan Postman collection dan environment yang tidak berisi secret.
