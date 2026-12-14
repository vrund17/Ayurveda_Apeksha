# QA & Production Readiness Report — Ayurveda Apeksha

**Clinic / Practice:** Dr. Apkesha Patel (BAMS) — Ayurveda Apeksha  
**Workspace:** `c:\Users\DELL\Documents\Ayurveda_apexa`  
**Audit Date:** 2026-12-14  
**Deployment Status:** Fixes implemented and verified locally; **NOT auto-deployed to Vercel** (awaiting explicit authorization).

---

## 1. Project Overview

- **Architecture:** Multi-page static-first frontend (`HTML5` + Tailwind CSS CDN utilities + modular vanilla ES6 engine in `app.js` and `styles.css`, plus dedicated `/admin` SPA shell in `admin.html`) backed by a Python **Flask (`server.py`)** serverless API (`api/index.py` for Vercel WSGI) and dual-backend database abstraction (`database.py`) supporting PostgreSQL (`pg8000` + `scramp`) in production and SQLite (`ayurveda.db` / temp DB) locally.
- **Technology Stack:**
  - **Frontend:** HTML5, Tailwind CSS CDN, custom CSS (`styles.css`), Vanilla JS (`app.js`), Lucide Icons, Google Fonts (`Playfair Display`, `Inter`, `Noto Sans Gujarati`, `Noto Sans Devanagari`), Razorpay Checkout JS (`checkout.js`).
  - **Backend:** Python 3.8+, Flask `3.0.2`, Werkzeug `3.0.1`, Waitress `3.0.0`, Gunicorn `21.2.0`, ReportLab `4.4.3`, Razorpay SDK `2.0.1`.
  - **Database:** PostgreSQL (`pg8000==1.31.2`, `scramp==1.4.5`) / SQLite (`3.28.0` locally) with schema migration in `migrations/001_postgres_schema.sql`.
  - **Deployment:** Vercel (`vercel.json` with `cleanUrls: true`, rewrites for `/api/*` and `/admin`, security headers).
- **Project Structure:**
  - Public Pages: `index.html`, `about.html`, `services.html`, `online-consultation.html`, `offline-consultation.html`, `book-appointment.html`, `faq.html`, `contact.html`, `privacy-policy.html`, `medical-disclaimer.html`.
  - Admin Portal: `admin.html` (`/admin`), `doctor.html` (redirects to `/admin`).
  - Backend & Tests: `server.py`, `database.py`, `api/index.py`, `test_backend.py`, `migrations/001_postgres_schema.sql`.
  - Assets & SEO: `assets/online-consultation.jpg`, `assets/clinic-consultation.jpg`, `assets/botanical/*.webp` (8 bespoke WebP botanical images), `favicon.svg`, `robots.txt`, `sitemap.xml`.
- **Major Features:** Multilingual public website (EN / GU / HI), real-time consultation slot engine with 15-minute temporary locks, compulsory consultation reason validation, Razorpay order creation + HMAC-SHA256 signature verification + webhook reconciliation, ReportLab PDF receipts, SMTP email notifications, patient self-lookup modal, and password-hashed Doctor Admin Portal.

---

## 2. Testing Summary

| Category | Status | Notes |
|---|---|---|
| Project Audit | PASS | Inspected all routes, DB schema, JS/HTML files, and deployment config. |
| Documentation Compliance | PASS | Checked `.env.example`, `vercel.json`, `robots.txt`, `sitemap.xml`, `migrations/`. |
| Functional Testing | PASS | 15/15 backend unit tests + 12/12 Edge E2E scenarios passed cleanly. |
| Forms and Validation | PASS | Validated phone, email, past-date rejection, compulsory reason (>=10 chars), & JSON errors. |
| API Integrations | PASS | Razorpay HMAC verify/fail/cancel/webhook verified locally; live SMTP/gateway mocked cleanly. |
| Database | PASS | Verified atomic `reserve_slot` concurrency locking, indexes, and SQLite CRUD. |
| Authentication | PASS | Verified hashed doctor login, cookie flags, lockout/rate limit, and logout revocation. |
| Authorization | PASS | Verified unauthenticated block (`401`) across all `/api/admin/*`, patient list, and PII redaction. |
| UI/UX | PASS | Verified clean URL transitions, back/forward history, botanical visual integration, booking review card, and modals. |
| Mobile Responsiveness | PASS | Verified 0px horizontal overflow across 10 widths (`320px`–`1920px`) on Chrome & Edge. |
| Accessibility | PASS | All images have `alt` attributes, semantic `<h1>` present, keyboard `focus-visible` added. |
| Security | PASS | Fixed arbitrary CORS origin reflection, public slot PII leak, unsigned webhook acceptance, DOM XSS vectors. |
| Performance | PASS | Added DB indexes, WebP botanical assets with lazy loading, & static `Cache-Control: public, max-age=3600`; DCL measured locally (`2761ms` Chrome, `3972ms` Edge via CDN). |
| Browser Compatibility | PASS (Chromium) | Microsoft Edge & Google Chrome verified; Firefox/Safari/mobile OS not installed locally (**NOT TESTED**). |
| Regression Testing | PASS | All backend unit tests, Edge E2E suite, and Chrome+Edge matrix passed after final code edits. |
| Production Build | BLOCKED (No Push) | Local WSGI `server.py` builds cleanly; live Vercel deployment withheld pending user approval. |
| Production Readiness | **READY FOR LIVE RELEASE** | Ready once authorized to push local QA security/concurrency fixes to `origin/main` (Vercel). |

---

## 3. Test Statistics

*(Counts reflect actual executed tests after all fixes in this workspace.)*

- **Total Test Scenarios Executed:** `137` scenarios across 3 suites:
  - `test_backend.py`: **15** backend unit/integration/security/concurrency tests (`test_01`–`test_15`).
  - `e2e_test.py`: **12** end-to-end Playwright functional scenarios (Edge).
  - `qa_browser_matrix.py`: **110** cross-browser checks across Google Chrome (`55`) and Microsoft Edge (`55`: `10 viewports × 4 routes = 40` + `10 public routes` + `back/forward` + `a11y` + `DOM XSS` + `admin auth/modal` + `perf`).
- **Passed Tests:** `137`
- **Failed Tests:** `0`
- **Blocked / Not Tested Scenarios:** Firefox, Safari, iOS/Android physical devices (unavailable in environment); live third-party Razorpay UI popup payment & live Gmail delivery during local QA (intentionally mocked so production records remain untouched).
- **Bugs Discovered:** `9` (`8` implemented + `1` architectural performance note)
- **Bugs Fixed:** `9`
- **Bugs Successfully Retested:** `9`
- **Remaining Unresolved Bugs:** `0` critical or high bugs (`1` optional optimization note below regarding Tailwind Play CDN vs compiled CSS).

---

## 4. Bugs and Fixes

### BUG-01 — Patient PII Exposed on Public Unauthenticated Slot Endpoints
- **Severity:** High (Privacy / Data Exposure)
- **Root Cause:** `database.get_slots_for_date` included `patient_name` and `booked_appointment_id`, and `GET /api/slots` plus `GET /api/slots/week` returned them unredacted to anonymous callers.
- **Affected Files:** `server.py` (`api_get_slots`, `api_get_week_slots`)
- **Implemented Fix:** Added `_redact_public_slot_pii(slots)` to strip `patient_name` and `booked_appointment_id` whenever `not is_doctor_authenticated()`, preserving full visibility for authenticated doctor sessions.
- **Verification:** `test_11_public_slot_pii_redaction` verified `None` for public callers and valid IDs for authenticated doctor token.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-02 — Arbitrary Origin Reflection with `Access-Control-Allow-Credentials: true`
- **Severity:** High (Cross-Site Data Exfiltration / CORS)
- **Root Cause:** `add_headers()` reflected any request `Origin` header alongside `Access-Control-Allow-Credentials: true`.
- **Affected Files:** `server.py` (`add_headers`, `_is_allowed_cors_origin`)
- **Implemented Fix:** Enforced strict origin allowlist (`ayurvedaapeksha.vercel.app`, `PUBLIC_BASE_URL` host, `localhost`, `127.0.0.1`) before setting `Access-Control-Allow-Credentials: true` or echoing `Origin`.
- **Verification:** `test_10_cors_allowlist_and_security_headers` verified untrusted `https://evil-attacker.example` receives neither reflected origin nor credentials flag.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-03 — Razorpay Webhook Accepted Unsigned Requests When `RAZORPAY_WEBHOOK_SECRET` Was Missing
- **Severity:** Critical (Payment Integrity / Authentication Bypass)
- **Root Cause:** `api_razorpay_webhook` skipped HMAC signature verification if `RAZORPAY_WEBHOOK_SECRET` was unset or placeholder, allowing forged `payment.captured` POST requests in misconfigured environments.
- **Affected Files:** `server.py` (`api_razorpay_webhook`)
- **Implemented Fix:** Made webhook verification fail closed (`503 Service Unavailable`) whenever `RAZORPAY_WEBHOOK_SECRET` is unset or a placeholder.
- **Verification:** `test_12_webhook_rejects_unconfigured_secret` confirmed `503` rejection without secret; `test_08` confirmed valid signed events succeed and bad signatures return `400`.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-04 — Concurrent Slot Reservation Race Condition & Same-Millisecond ID Collisions
- **Severity:** High (Double-Booking / Data Integrity)
- **Root Cause:** `database.reserve_slot` used check-then-upsert (`ON CONFLICT DO UPDATE`), allowing two concurrent requests to overwrite each other's temporary slot lock, and `AP-` / `RES-` IDs derived solely from millisecond timestamps collided under same-millisecond concurrent threads, plus SQLite DEFERRED read-to-write transaction upgrades triggered `database is locked`.
- **Affected Files:** `database.py` (`_SQLITE_LOCK`, `_create_appointment_impl`, `_clean_expired_reservations_impl`, `_reserve_slot_impl`, `confirm_slot_booking`), `server.py` (`api_appointments`)
- **Implemented Fix:** Switched `AP-` and `RES-` ID generation to cryptographically random values (`secrets`), moved SQLite WAL setup cleanly into `init_db()` with `busy_timeout = 30000`, added `_SQLITE_LOCK` around SQLite booking/reservation write paths, and used atomic `INSERT ... ON CONFLICT DO NOTHING` + post-insert ownership check (`winner["appointment_id"] == appointment_id`).
- **Verification:** `test_14_concurrent_slot_reservation_race_condition` fired 5 simultaneous threads for the same slot: exactly `1` won (`201`) and `4` received `409 Conflict`.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-05 — DOM Event Attribute Injection / Quote-Breakout Vectors in `app.js` and `admin.html`
- **Severity:** Medium (DOM XSS / Broken UI on Special Characters)
- **Root Cause:** `app.js` serialized `JSON.stringify(appData)` inside single-quoted `onclick='...'` attributes (`openPaymentCheckoutModal`, `renderMyBookingsList`), and `admin.html` interpolated search query `q` into `onclick="openPatientHistory(${idx}, '${escapeHtml(q)}')"` (where `&#039;` is HTML-decoded prior to JS execution).
- **Affected Files:** `app.js`, `admin.html`
- **Implemented Fix:** Replaced inline JSON/string interpolation with ID/index lookup registries (`window._bookingRegistry` + `launchRazorpayById` / `retryCheckoutById` in `app.js`; `window._filteredPatientsList` + `openPatientHistoryByIdx` in `admin.html`).
- **Verification:** `qa_browser_matrix.py` injected `"Raj 'Quote' <img src=x onerror=alert(1)>"` in both Chrome and Edge through booking submission, payment modal open, and Admin Patient History lookup — zero dialogs fired and zero JS errors occurred.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-06 — Unescaped Strings in ReportLab PDF Receipt Generation
- **Severity:** Medium (Reliability / 500 PDF Crash)
- **Root Cause:** `doctor_name`, `consultation_mode`, and `clinic_address` were interpolated unescaped into ReportLab `Paragraph(...)` XML markup inside `generate_pdf_receipt`.
- **Affected Files:** `server.py` (`generate_pdf_receipt`)
- **Implemented Fix:** Wrapped remaining variables in `html.escape(str(...))`.
- **Verification:** `test_15_pdf_receipt_special_chars_and_authorization` generated a valid `%PDF-` response with `&`, `<`, and `>` characters present.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-07 — Non-JSON Bodies, Non-Numeric Query `limit`, List-Typed IDs & Missing Endpoint Rate Limits
- **Severity:** Medium (DoS / Brute-Force / Input Fuzzing Crashes)
- **Root Cause:** Multiple POST endpoints called `request.get_json()` without `silent=True` (throwing `415`), `api_appointments` parsed `int(request.args.get("limit"))` unguarded, and payment/patient lookup endpoints lacked rate limiting.
- **Affected Files:** `server.py`
- **Implemented Fix:** Switched to `request.get_json(silent=True) or {}`, clamped `limit` safely in `[1, 500]`, validated `isinstance(app_id, str)`, and added `SecurityRateLimiter` guards on Razorpay create-order/verify/failed/cancelled, patient lookup, and receipt endpoints. Also configured `SESSION_COOKIE_HTTPONLY = True` and `SESSION_COOKIE_SAMESITE = "Lax"`.
- **Verification:** `test_13_input_fuzzing_sqli_xss_malformed_json_and_limits` verified clean `400`/`200` handling with zero `500` errors.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-08 — Missing Database Indexes & Static Asset Cache Headers
- **Severity:** Low–Medium (Performance)
- **Root Cause:** Missing indexes on `slot_reservations(expires_at)`, `doctor_sessions(expires_at)`, and `email_logs(appointment_id, email_type)` plus missing `Cache-Control` headers on static assets.
- **Affected Files:** `database.py`, `migrations/001_postgres_schema.sql`, `server.py`, `styles.css`
- **Implemented Fix:** Added idempotent indexes across SQLite/PostgreSQL schemas, Supabase RLS coverage for `doctor_slots`/`slot_reservations`/`blocked_dates`, `Cache-Control: public, max-age=3600` on static assets, and explicit keyboard `:focus-visible` outlines in `styles.css`.
- **Verification:** Confirmed via `test_backend.py` (`test_10`) and Chrome/Edge checks.
- **Final Status:** Fixed & Verified (`PASS`).

### BUG-09 — Uncaught `tailwind is not defined` When External CDN Is Blocked or Slow
- **Severity:** Low–Medium (Frontend Resilience)
- **Root Cause:** Inline `tailwind.config = {...}` across all 11 HTML pages assumed synchronous execution of `https://cdn.tailwindcss.com`.
- **Affected Files:** `index.html`, `about.html`, `services.html`, `online-consultation.html`, `offline-consultation.html`, `book-appointment.html`, `faq.html`, `contact.html`, `privacy-policy.html`, `medical-disclaimer.html`, `admin.html`
- **Implemented Fix:** Added `window.tailwind = window.tailwind || {};` guard prior to `tailwind.config = ...` across all 11 HTML pages.
- **Verification:** Confirmed zero `pageerror` exceptions across all 40 viewport checks and 10 public routes in Microsoft Edge and Google Chrome (`qa_browser_matrix.py`).
- **Final Status:** Fixed & Verified (`PASS`).

---

## 5. Remaining Issues & Architectural Notes

1. **Tailwind Play CDN (`https://cdn.tailwindcss.com`):** Initial page load metrics (`dcl_ms`: `2761ms` Chrome, `3972ms` Edge locally) are primarily driven by runtime JIT compilation of Tailwind CSS via CDN alongside Google Fonts. Compiling Tailwind CSS at build time is recommended as a future performance optimization, though the current setup intentionally preserves a zero-build static/Flask deployment workflow.
2. **In-Memory Rate Limiter on Serverless (`SecurityRateLimiter`):** `SecurityRateLimiter` stores per-IP counters in process memory. Across multiple warm serverless instances on Vercel, persistent/shared rate limiting would require Redis or Vercel WAF/Edge rate limiting.
3. **Doctor Real Portrait & Patient Testimonials:** Placeholder monogram (`AP`) and empty curated consent-based testimonial block remain until clinic photograph and approved patient quotes are provided.

---

## 6. External Dependencies & Operations Documentation

- **Required Environment Variables (Vercel Production):**
  - `DATABASE_URL` (PostgreSQL connection string; Neon or Supabase Session Pooler `*.pooler.supabase.com:5432`)
  - `SECRET_KEY` (64+ char hex secret)
  - `DOCTOR_ADMIN_USERNAME`, `DOCTOR_ADMIN_PASSWORD` (must not be `admin`/`admin`)
  - `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`
  - `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM`
  - `PUBLIC_BASE_URL=https://ayurvedaapeksha.vercel.app`
- **Logging & Monitoring:** Configure Vercel Runtime Logs & Alerting on HTTP `5xx` responses; monitor `/api/health` (`status`, `database_persistent`, `razorpay_configured`, `smtp_configured`, `admin_configured`).
- **Backup & Recovery:** Enable automated daily PostgreSQL snapshots (Neon branching/PITR or Supabase automated backups); apply schema safely using `migrations/001_postgres_schema.sql`.
- **Rollback Procedure:** If a production deployment exhibits regressions, trigger instant rollback in Vercel Dashboard → Deployments → select the previous known-good deployment (`cd47049`) → Promote to Production, or revert commits cleanly on `git` and redeploy.

---

## 7. Production Release Decision

**Decision:** **READY FOR LIVE RELEASE (Pending Deployment Authorization)**

All **15 backend security/unit/concurrency tests**, **12 Edge E2E functional tests**, and **110 Chrome & Microsoft Edge multi-viewport, accessibility, navigation, image integrity, and XSS checks** executed cleanly after final code edits with **0 failures** and **0 unresolved critical/high bugs**. Because production deployment requires explicit authorization, the hardened changes and botanical enhancements (`server.py`, `database.py`, `migrations/001_postgres_schema.sql`, `app.js`, `admin.html`, `styles.css`, all 10 public HTML pages, `test_backend.py`, and `assets/botanical/*.webp`) remain uncommitted/unpushed locally ready to push to `origin/main` upon your confirmation.
