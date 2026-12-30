"""
Comprehensive Automated Test Suite for Dr. Apkesha Patel Ayurvedic Practice.
Uses an isolated temporary SQLite database so production ayurveda.db is never polluted.
"""

import os
import json
import time
import hmac
import hashlib
import tempfile
import unittest
from datetime import timedelta
from unittest.mock import patch, MagicMock

# Isolate test database before importing server/database
_tmp_db_fd, _tmp_db_path = tempfile.mkstemp(prefix="ayurveda_test_", suffix=".db")
os.close(_tmp_db_fd)
os.environ["AYURVEDA_DB_PATH"] = _tmp_db_path
os.environ["AYURVEDA_SKIP_DOTENV"] = "1"
os.environ["DOCTOR_ADMIN_USERNAME"] = "test_doctor"
os.environ["DOCTOR_ADMIN_PASSWORD"] = "SecureTestPass!2026"
os.environ.pop("DATABASE_URL", None)
os.environ.pop("POSTGRES_URL", None)

import database as db
from server import app, security_limiter


class AyurvedaSystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        db.init_db()
        cls.client = app.test_client()
        cls.doctor_token = db.create_doctor_session("test_doctor")
        cls.auth_headers = {"Authorization": f"Bearer {cls.doctor_token}"}
        cls.future_date_1 = (db.now_ist().date() + timedelta(days=2)).strftime("%Y-%m-%d")
        cls.future_date_2 = (db.now_ist().date() + timedelta(days=3)).strftime("%Y-%m-%d")
        cls.future_date_3 = (db.now_ist().date() + timedelta(days=4)).strftime("%Y-%m-%d")
        cls.past_date = (db.now_ist().date() - timedelta(days=2)).strftime("%Y-%m-%d")

    @classmethod
    def tearDownClass(cls):
        try:
            if os.path.exists(_tmp_db_path):
                os.remove(_tmp_db_path)
        except Exception:
            pass

    def setUp(self):
        security_limiter.endpoint_counts.clear()
        security_limiter.login_attempts.clear()
        os.environ.pop("RAZORPAY_KEY_ID", None)
        os.environ.pop("RAZORPAY_KEY_SECRET", None)
        os.environ.pop("RAZORPAY_WEBHOOK_SECRET", None)

    def _create_helper_appointment(self, mode="online", date_val=None, time_slot="02:00 PM – 02:30 PM", reason="Chronic digestion acidity and bloating for 3 months"):
        is_online = "online" in mode.lower()
        p = {
            "patient_name": "Test Patient",
            "patient_age": 34,
            "patient_sex": "Female",
            "patient_address": "12 Shanti Nagar, Station Road, Lunawada, Mahisagar, Gujarat 389230",
            "phone": "9824011223",
            "email": "test@example.com",
            "language": "English",
            "consultation_mode": "Online Video Call" if is_online else "In-Person (Lunawada)",
            "appointment_date": date_val or self.future_date_1,
            "time_slot": time_slot,
            "health_concern": "general",
            "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
            "comorbidities": {"selected": ["None"], "other": ""},
            "current_medications": "None",
            "known_allergies": {"status": "No known allergies", "details": ""},
            "reason_for_consultation": reason
        }
        res = self.client.post("/api/appointments", json=p)
        return res

    def test_01_health_and_doctor_info(self):
        res_h = self.client.get("/api/health")
        self.assertEqual(res_h.status_code, 200)
        self.assertEqual(res_h.get_json()["status"], "ok")

        res = self.client.get("/api/doctor-info")
        self.assertEqual(res.status_code, 200)
        doc = res.get_json()["doctor"]
        self.assertEqual(doc["doctor_name"], "Dr. Apkesha Patel")
        self.assertEqual(float(doc["online_fee"]), 600.0)
        self.assertEqual(float(doc["in_clinic_fee"]), 500.0)
        self.assertEqual(doc["payment_policy"], "required_all")
        self.assertFalse(doc["razorpay_configured"])

        # DATABASE_URL extractor handles Neon 'psql ...' CLI copy-paste safely
        with patch.dict(os.environ, {"DATABASE_URL": "psql 'postgresql://user:pass@ep-demo.neon.tech/neondb?sslmode=require'"}):
            self.assertEqual(db.get_database_url(), "postgresql://user:pass@ep-demo.neon.tech/neondb?sslmode=require")

    def test_02_booking_validation_and_required_reason(self):
        # 1. Invalid phone rejected
        r1 = self.client.post("/api/appointments", json={
            "patient_name": "Ramesh Patel",
            "patient_age": 42,
            "patient_sex": "Male",
            "patient_address": "House 4, Main Bazar, Lunawada, Mahisagar, Gujarat 389230",
            "phone": "12345",
            "appointment_date": self.future_date_1,
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "health_concern": "digestive",
            "reason_for_consultation": "Valid reason more than ten chars"
        })
        self.assertEqual(r1.status_code, 400)

        # 2. Past date rejected
        r2 = self.client.post("/api/appointments", json={
            "patient_name": "Ramesh Patel",
            "patient_age": 42,
            "patient_sex": "Male",
            "patient_address": "House 4, Main Bazar, Lunawada, Mahisagar, Gujarat 389230",
            "phone": "9825012345",
            "appointment_date": self.past_date,
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": "Valid reason more than ten chars"
        })
        self.assertEqual(r2.status_code, 400)

        # 2b. Empty / too-short reason rejected (compulsory >= 10 chars)
        r_short = self.client.post("/api/appointments", json={
            "patient_name": "Ramesh Patel",
            "patient_age": 42,
            "patient_sex": "Male",
            "patient_address": "House 4, Main Bazar, Lunawada, Mahisagar, Gujarat 389230",
            "phone": "9825012345",
            "appointment_date": self.future_date_1,
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "health_concern": "digestive",
            "reason_for_consultation": "Short"
        })
        self.assertEqual(r_short.status_code, 400)

        # 3. Valid Gujarati reason accepted & online fee is ₹600
        r3 = self.client.post("/api/appointments", json={
            "patient_name": "દિલીપભાઈ શાહ",
            "patient_age": 51,
            "patient_sex": "Male",
            "patient_address": "૧૨, શાંતિ નગર, લુણાવાડા, મહીસાગર, ગુજરાત ૩૮૯૨૩૦",
            "phone": "9825099887",
            "email": "",
            "language": "Gujarati",
            "appointment_date": self.future_date_1,
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "health_concern": "digestive",
            "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
            "comorbidities": {"selected": ["None"], "other": ""},
            "current_medications": "None",
            "known_allergies": {"status": "No known allergies", "details": ""},
            "reason_for_consultation": "પાચન અને એસિડિટીની સમસ્યા માટે પરામર્શ"
        })
        self.assertEqual(r3.status_code, 201)
        self.assertEqual(r3.get_json()["appointment"]["fee"], 600.0)
        self.assertTrue(r3.get_json()["payment_required"])

        # 4. In-person clinic fee is ₹500 and requires payment under required_all
        r4 = self.client.post("/api/appointments", json={
            "patient_name": "अमित शर्मा",
            "patient_age": 38,
            "patient_sex": "Male",
            "patient_address": "१४, मुख्य मार्ग, लूणावाडा, महीसागर, गुजरात 389230",
            "phone": "9876543210",
            "language": "Hindi",
            "appointment_date": self.future_date_1,
            "time_slot": "05:00 PM – 05:30 PM",
            "consultation_mode": "In-Person (Lunawada)",
            "health_concern": "joint",
            "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
            "comorbidities": {"selected": ["None"], "other": ""},
            "current_medications": "None",
            "known_allergies": {"status": "No known allergies", "details": ""},
            "reason_for_consultation": "जोड़ों के दर्द और सूजन हेतु परामर्श"
        })
        self.assertEqual(r4.status_code, 201)
        self.assertEqual(r4.get_json()["appointment"]["fee"], 500.0)
        self.assertTrue(r4.get_json()["payment_required"])
        self.assertFalse(r4.get_json()["allow_pay_at_clinic"])

    def test_03_double_booking_and_blocked_date_prevention(self):
        r1 = self._create_helper_appointment(date_val=self.future_date_2, time_slot="02:30 PM – 03:00 PM")
        self.assertEqual(r1.status_code, 201)

        # Duplicate reservation on same date/mode/slot returns 409
        r2 = self._create_helper_appointment(date_val=self.future_date_2, time_slot="02:30 PM – 03:00 PM")
        self.assertEqual(r2.status_code, 409)

        # Block date via admin API
        rb = self.client.post("/api/schedule/block-date", json={
            "blocked_date": self.future_date_3,
            "mode": "all",
            "reason": "Clinic Holiday"
        }, headers=self.auth_headers)
        self.assertEqual(rb.status_code, 200)

        r3 = self._create_helper_appointment(date_val=self.future_date_3, time_slot="02:00 PM – 02:30 PM")
        self.assertEqual(r3.status_code, 409)

        # Unblock date
        self.client.delete("/api/schedule/block-date", json={"blocked_date": self.future_date_3, "mode": "all"}, headers=self.auth_headers)

    def test_04_razorpay_missing_credentials_returns_503_never_fake_order(self):
        r = self._create_helper_appointment(date_val=self.future_date_2, time_slot="03:00 PM – 03:30 PM")
        app_id = r.get_json()["appointment"]["id"]

        res = self.client.post("/api/payments/razorpay/create-order", json={"appointment_id": app_id})
        self.assertEqual(res.status_code, 503)
        data = res.get_json()
        self.assertFalse(data["success"])
        self.assertFalse(data["configured"])
        self.assertNotIn("order_id", data)

    def test_05_razorpay_order_verify_idempotency_and_failures(self):
        os.environ["RAZORPAY_KEY_ID"] = "rzp_test_unit123456"
        os.environ["RAZORPAY_KEY_SECRET"] = "unit_test_secret_xyz"

        r = self._create_helper_appointment(date_val=self.future_date_2, time_slot="03:30 PM – 04:00 PM")
        app_id = r.get_json()["appointment"]["id"]

        fake_client = MagicMock()
        fake_client.order.create.return_value = {"id": "order_real_mock_001", "amount": 60000, "currency": "INR"}

        with patch("server.razorpay.Client", return_value=fake_client):
            order_res = self.client.post("/api/payments/razorpay/create-order", json={"appointment_id": app_id})
            self.assertEqual(order_res.status_code, 200)
            order_data = order_res.get_json()
            self.assertEqual(order_data["order_id"], "order_real_mock_001")
            self.assertEqual(order_data["amount"], 60000)

        # Tampered signature rejected
        bad_verify = self.client.post("/api/payments/razorpay/verify", json={
            "appointment_id": app_id,
            "razorpay_order_id": "order_real_mock_001",
            "razorpay_payment_id": "pay_test_001",
            "razorpay_signature": "tampered_sig"
        })
        self.assertEqual(bad_verify.status_code, 400)
        self.assertEqual(db.get_appointment(app_id)["status"], "Payment Failed")

        # Unverified receipt must be rejected
        self.assertEqual(self.client.get(f"/api/payments/{app_id}/receipt.pdf?phone=9824011223").status_code, 400)

        # Valid signature confirms appointment & triggers HTML email notification
        pay_id = "pay_test_002"
        msg = f"order_real_mock_001|{pay_id}".encode("utf-8")
        sig = hmac.new(b"unit_test_secret_xyz", msg, hashlib.sha256).hexdigest()

        os.environ["SMTP_HOST"] = "smtp.gmail.com"
        os.environ["SMTP_PORT"] = "587"
        os.environ["SMTP_USER"] = "sender@example.com"
        os.environ["SMTP_PASSWORD"] = "app-pass-123"
        mock_smtp = MagicMock()
        with patch("server.smtplib.SMTP", return_value=mock_smtp):
            good_verify = self.client.post("/api/payments/razorpay/verify", json={
                "appointment_id": app_id,
                "razorpay_order_id": "order_real_mock_001",
                "razorpay_payment_id": pay_id,
                "razorpay_signature": sig
            })
        os.environ.pop("SMTP_HOST", None)
        os.environ.pop("SMTP_USER", None)
        os.environ.pop("SMTP_PASSWORD", None)

        self.assertEqual(good_verify.status_code, 200)
        self.assertEqual(good_verify.get_json()["appointment"]["status"], "Confirmed")
        self.assertEqual(good_verify.get_json()["appointment"]["payment_status"], "Successful")
        # Doctor email + Patient email dispatched as multipart HTML+plain
        import email as py_email
        self.assertEqual(mock_smtp.sendmail.call_count, 2)
        doctor_parsed = py_email.message_from_string(mock_smtp.sendmail.call_args_list[0][0][2])
        html_parts = [p.get_payload(decode=True).decode("utf-8") for p in doctor_parsed.walk() if p.get_content_type() == "text/html"]
        self.assertTrue(html_parts)
        self.assertIn("pay_test_002", html_parts[0])
        self.assertIn("Chronic digestion acidity", html_parts[0])

        # Duplicate verify is idempotent
        dup_verify = self.client.post("/api/payments/razorpay/verify", json={
            "appointment_id": app_id,
            "razorpay_order_id": "order_real_mock_001",
            "razorpay_payment_id": pay_id,
            "razorpay_signature": sig
        })
        self.assertEqual(dup_verify.status_code, 200)
        self.assertTrue(dup_verify.get_json().get("already_verified"))

        # Unverified direct /api/payments/verify blocked
        r_unverified = self.client.post("/api/payments/verify", json={"appointment_id": app_id, "payment_method": "card"})
        self.assertEqual(r_unverified.status_code, 400)

        # PDF receipt protected: unauthorized returns 401, wrong phone 403, valid phone 200
        self.assertEqual(self.client.get(f"/api/payments/{app_id}/receipt.pdf").status_code, 401)
        self.assertEqual(self.client.get(f"/api/payments/{app_id}/receipt.pdf?phone=9999999999").status_code, 403)
        pdf_ok = self.client.get(f"/api/payments/{app_id}/receipt.pdf?phone=9824011223")
        self.assertEqual(pdf_ok.status_code, 200)
        self.assertTrue(pdf_ok.data.startswith(b"%PDF"))

    def test_06_cancelled_payment_releases_slot_and_safe_retry(self):
        os.environ["RAZORPAY_KEY_ID"] = "rzp_test_unit123456"
        os.environ["RAZORPAY_KEY_SECRET"] = "unit_test_secret_xyz"

        # Online slot created then cancelled
        r1 = self._create_helper_appointment(date_val=self.future_date_3, time_slot="07:00 PM – 07:30 PM")
        app_id = r1.get_json()["appointment"]["id"]

        # Clinic & Online both disallow pay-at-clinic when policy is required_all
        r_clinic_for_online = self.client.post("/api/payments/pay-at-clinic", json={"appointment_id": app_id})
        self.assertEqual(r_clinic_for_online.status_code, 403)

        # Cancel checkout releases slot
        r_cancel = self.client.post("/api/payments/razorpay/cancelled", json={"appointment_id": app_id})
        self.assertEqual(r_cancel.status_code, 200)
        self.assertEqual(r_cancel.get_json()["appointment"]["status"], "Payment Cancelled")

        # Safe payment retry re-reserves slot for the same appointment if still free
        fake_client = MagicMock()
        fake_client.order.create.return_value = {"id": "order_retry_001", "amount": 60000, "currency": "INR"}
        with patch("server.razorpay.Client", return_value=fake_client):
            retry_res = self.client.post("/api/payments/razorpay/create-order", json={"appointment_id": app_id})
            self.assertEqual(retry_res.status_code, 200)

        # Cancel again to release slot, then another patient books the slot
        self.client.post("/api/payments/razorpay/cancelled", json={"appointment_id": app_id})
        r2 = self._create_helper_appointment(date_val=self.future_date_3, time_slot="07:00 PM – 07:30 PM")
        self.assertEqual(r2.status_code, 201)

        # Retry for cancelled app_id must now fail cleanly with 409 because slot is taken
        with patch("server.razorpay.Client", return_value=fake_client):
            retry_taken = self.client.post("/api/payments/razorpay/create-order", json={"appointment_id": app_id})
            self.assertEqual(retry_taken.status_code, 409)

    def test_07_admin_auth_security_and_portal_endpoints(self):
        # Unauthenticated blocked across all protected routes
        self.assertEqual(self.client.get("/api/appointments").status_code, 401)
        self.assertEqual(self.client.get("/api/admin/stats").status_code, 401)
        self.assertEqual(self.client.get("/api/admin/patients").status_code, 401)
        self.assertEqual(self.client.get("/api/admin/payments").status_code, 401)
        self.assertEqual(self.client.get("/api/contact").status_code, 401)
        self.assertIn(self.client.get("/api/doctor/decision?id=AP-1&action=cancel").status_code, (404, 405))
        self.assertEqual(self.client.post("/api/doctor/decision", json={"id": "AP-1", "action": "cancel"}).status_code, 401)

        # Wrong password rejected
        bad_login = self.client.post("/api/auth/login", json={"username": "test_doctor", "password": "wrong"})
        self.assertEqual(bad_login.status_code, 401)

        # Valid login works
        good_login = self.client.post("/api/auth/login", json={"username": "test_doctor", "password": "SecureTestPass!2026"})
        self.assertEqual(good_login.status_code, 200)
        tok = good_login.get_json()["token"]
        hdrs = {"Authorization": f"Bearer {tok}"}

        # Stats, patients, payments work
        stats_res = self.client.get("/api/admin/stats", headers=hdrs)
        self.assertEqual(stats_res.status_code, 200)
        stats = stats_res.get_json()["stats"]
        self.assertGreaterEqual(stats["total_appointments"], 1)
        self.assertGreaterEqual(stats["total_revenue"], 600.0)

        self.assertEqual(self.client.get("/api/admin/patients", headers=hdrs).status_code, 200)
        self.assertEqual(self.client.get("/api/admin/payments", headers=hdrs).status_code, 200)

        # Logout revokes session
        self.assertEqual(self.client.post("/api/auth/logout", headers=hdrs).status_code, 200)
        self.assertEqual(self.client.get("/api/admin/stats", headers=hdrs).status_code, 401)

    def test_08_webhook_signature_and_idempotency(self):
        orig_wh = os.environ.get("RAZORPAY_WEBHOOK_SECRET")
        try:
            os.environ["RAZORPAY_WEBHOOK_SECRET"] = "whsec_test_secret"
            r = self._create_helper_appointment(date_val=self.future_date_3, time_slot="08:00 PM – 08:30 PM")
            app_id = r.get_json()["appointment"]["id"]

            payload = {
                "entity": "event",
                "id": "evt_unit_001",
                "event": "payment.captured",
                "payload": {
                    "payment": {
                        "entity": {
                            "id": "pay_wh_unit_001",
                            "order_id": "order_wh_unit_001",
                            "amount": 60000,
                            "currency": "INR",
                            "status": "captured",
                            "method": "upi",
                            "notes": {"appointment_id": app_id}
                        }
                    }
                }
            }
            raw = json.dumps(payload).encode("utf-8")
            sig = hmac.new(b"whsec_test_secret", raw, hashlib.sha256).hexdigest()

            # Bad signature rejected
            self.assertEqual(self.client.post("/api/payments/razorpay/webhook", data=raw, headers={"X-Razorpay-Signature": "bad"}).status_code, 400)

            # Good signature processed
            res1 = self.client.post("/api/payments/razorpay/webhook", data=raw, headers={"X-Razorpay-Signature": sig})
            self.assertEqual(res1.status_code, 200)
            self.assertEqual(res1.get_json()["status"], "success")
            self.assertEqual(db.get_appointment(app_id)["status"], "Confirmed")

            # Duplicate ignored
            res2 = self.client.post("/api/payments/razorpay/webhook", data=raw, headers={"X-Razorpay-Signature": sig})
            self.assertEqual(res2.status_code, 200)
            self.assertEqual(res2.get_json()["status"], "ignored")
        finally:
            if orig_wh is None:
                os.environ.pop("RAZORPAY_WEBHOOK_SECRET", None)
            else:
                os.environ["RAZORPAY_WEBHOOK_SECRET"] = orig_wh

    def test_09_clean_urls_and_permanent_redirects(self):
        # Clean extensionless routes return 200
        for path in ("/", "/about", "/services", "/online-consultation", "/offline-consultation", "/book-appointment", "/contact", "/faq", "/privacy-policy", "/medical-disclaimer", "/admin"):
            with self.client.get(path) as res:
                self.assertEqual(res.status_code, 200, f"Clean route {path} failed with {res.status_code}")

        # Legacy .html routes and /doctor permanently redirect (301) to clean URLs
        redirects_expected = {
            "/index.html": "/",
            "/about.html": "/about",
            "/services.html": "/services",
            "/contact.html": "/contact",
            "/book-appointment.html": "/book-appointment",
            "/admin.html": "/admin",
            "/doctor": "/admin",
            "/doctor.html": "/admin",
        }
        for old_path, expected_loc in redirects_expected.items():
            with self.client.get(old_path) as res:
                self.assertEqual(res.status_code, 301, f"{old_path} expected 301, got {res.status_code}")
                self.assertTrue(res.headers.get("Location", "").endswith(expected_loc), f"{old_path} redirected to {res.headers.get('Location')}")

        # Sensitive path traversal / hidden file blocking
        for blocked in ("/.env", "/server.py", "/database.py", "/../secrets"):
            res = self.client.get(blocked)
            self.assertIn(res.status_code, (403, 404))

    def test_10_cors_allowlist_and_security_headers(self):
        # Untrusted origin must NOT receive Access-Control-Allow-Credentials or be reflected
        res_evil = self.client.get("/api/health", headers={"Origin": "https://evil-attacker.example"})
        self.assertEqual(res_evil.status_code, 200)
        self.assertNotEqual(res_evil.headers.get("Access-Control-Allow-Origin"), "https://evil-attacker.example")
        self.assertIsNone(res_evil.headers.get("Access-Control-Allow-Credentials"))

        # Trusted origin allowed with credentials
        res_ok = self.client.get("/api/health", headers={"Origin": "https://ayurvedaapeksha.vercel.app"})
        self.assertEqual(res_ok.headers.get("Access-Control-Allow-Origin"), "https://ayurvedaapeksha.vercel.app")
        self.assertEqual(res_ok.headers.get("Access-Control-Allow-Credentials"), "true")

        # Essential security & API cache-control headers present
        self.assertEqual(res_ok.headers.get("X-Content-Type-Options"), "nosniff")
        self.assertEqual(res_ok.headers.get("X-Frame-Options"), "SAMEORIGIN")
        self.assertIn("no-store", res_ok.headers.get("Cache-Control", ""))
        self.assertTrue(res_ok.headers.get("Content-Security-Policy"))
        self.assertTrue(res_ok.headers.get("Strict-Transport-Security"))

    def test_11_public_slot_pii_redaction(self):
        r = self._create_helper_appointment(date_val=self.future_date_3, time_slot="02:30 PM – 03:00 PM")
        self.assertEqual(r.status_code, 201)

        # Public unauthenticated caller sees availability but NOT patient_name or booked_appointment_id
        pub = self.client.get(f"/api/slots?date={self.future_date_3}&mode=online").get_json()
        target_pub = next(s for s in pub["slots"] if s["time_slot"] == "02:30 PM – 03:00 PM")
        self.assertTrue(target_pub["is_booked"])
        self.assertIsNone(target_pub["patient_name"])
        self.assertIsNone(target_pub["booked_appointment_id"])

        pub_week = self.client.get(f"/api/slots/week?start={self.future_date_3}").get_json()
        for s in pub_week["week"][0]["online"]["slots"]:
            self.assertIsNone(s["patient_name"])
            self.assertIsNone(s["booked_appointment_id"])

        # Authenticated doctor CAN view slot booking details
        auth = self.client.get(
            f"/api/slots?date={self.future_date_3}&mode=online",
            headers={"Authorization": f"Bearer {self.doctor_token}"}
        ).get_json()
        target_doc = next(s for s in auth["slots"] if s["time_slot"] == "02:30 PM – 03:00 PM")
        self.assertTrue(target_doc["booked_appointment_id"])

    def test_12_webhook_rejects_unconfigured_secret(self):
        orig_wh = os.environ.pop("RAZORPAY_WEBHOOK_SECRET", None)
        try:
            raw = json.dumps({"id": "evt_unauth_01", "event": "payment.captured", "payload": {}}).encode("utf-8")
            res = self.client.post("/api/payments/razorpay/webhook", data=raw)
            self.assertEqual(res.status_code, 503)
        finally:
            if orig_wh is not None:
                os.environ["RAZORPAY_WEBHOOK_SECRET"] = orig_wh

    def test_13_input_fuzzing_sqli_xss_malformed_json_and_limits(self):
        # 1. Malformed non-JSON payload returns clean JSON 400 rather than 415/500 crash
        r_bad = self.client.post("/api/appointments", data="not json{{{", content_type="text/plain")
        self.assertEqual(r_bad.status_code, 400)
        self.assertFalse(r_bad.get_json()["success"])

        # 2. List-typed ID in create-order handled cleanly
        r_type = self.client.post("/api/payments/razorpay/create-order", json={"appointment_id": ["AP-123"]})
        self.assertEqual(r_type.status_code, 400)

        # 3. XSS + SQLi strings + emoji in booking are safely stripped/stored cleanly without breaking DB
        r_xss = self.client.post("/api/appointments", json={
            "patient_name": "<script>alert(1)</script>Aarav Patel 😊",
            "patient_age": 29,
            "patient_sex": "Male",
            "patient_address": "101 Patel Park, <script>bad()</script>Lunawada, Mahisagar, Gujarat 389230",
            "phone": "9876543210",
            "email": "aarav@example.com",
            "consultation_mode": "Online Video Call",
            "appointment_date": self.future_date_3,
            "time_slot": "03:30 PM – 04:00 PM",
            "health_concern": "digestive",
            "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
            "comorbidities": {"selected": ["None"], "other": ""},
            "current_medications": "None",
            "known_allergies": {"status": "No known allergies", "details": ""},
            "reason_for_consultation": "'; DROP TABLE appointments; -- Chronic acidity & digestive heaviness 🌿"
        })
        self.assertEqual(r_xss.status_code, 201)
        app_saved = r_xss.get_json()["appointment"]
        self.assertNotIn("<script>", app_saved["patient_name"])

        # 4. Non-numeric limit param in admin GET handled cleanly without 500 ValueError
        r_lim = self.client.get(
            "/api/appointments?limit=notanumber",
            headers={"Authorization": f"Bearer {self.doctor_token}"}
        )
        self.assertEqual(r_lim.status_code, 200)
        self.assertTrue(r_lim.get_json()["success"])

        # 5. Direct unverified /api/payments/verify disabled
        r_dir = self.client.post("/api/payments/verify", json={"appointment_id": app_saved["id"]})
        self.assertEqual(r_dir.status_code, 400)

    def test_14_concurrent_slot_reservation_race_condition(self):
        import concurrent.futures
        target_slot = "04:00 PM – 04:30 PM"

        def book_attempt(idx):
            with app.test_client() as cli:
                return cli.post("/api/appointments", json={
                    "patient_name": f"Race Patient {idx}",
                    "patient_age": 31,
                    "patient_sex": "Male",
                    "patient_address": f"Plot {idx}, Race Colony, Lunawada, Mahisagar, Gujarat 389230",
                    "phone": f"987650000{idx}",
                    "consultation_mode": "Online Video Call",
                    "appointment_date": self.future_date_3,
                    "time_slot": target_slot,
                    "health_concern": "general",
                    "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
                    "comorbidities": {"selected": ["None"], "other": ""},
                    "current_medications": "None",
                    "known_allergies": {"status": "No known allergies", "details": ""},
                    "reason_for_consultation": f"Concurrent race test request number {idx}"
                }).status_code

        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
            codes = list(ex.map(book_attempt, range(5)))

        self.assertEqual(codes.count(201), 1, f"Expected exactly 1 reservation winner, got {codes}")
        self.assertEqual(codes.count(409), 4, f"Expected 4 conflict rejections, got {codes}")

    def test_15_pdf_receipt_special_chars_and_authorization(self):
        orig_id, orig_sec = os.environ.get("RAZORPAY_KEY_ID"), os.environ.get("RAZORPAY_KEY_SECRET")
        try:
            os.environ["RAZORPAY_KEY_ID"] = "rzp_test_pdf123"
            os.environ["RAZORPAY_KEY_SECRET"] = "sec_pdf_123456"

            r = self.client.post("/api/appointments", json={
                "patient_name": "Meera <Patel> & Co",
                "patient_age": 36,
                "patient_sex": "Female",
                "patient_address": "82 Shivam Society, Lunawada, Mahisagar, Gujarat 389230",
                "phone": "9876511122",
                "consultation_mode": "Online Video Call",
                "appointment_date": self.future_date_3,
                "time_slot": "08:30 PM – 09:00 PM",
                "health_concern": "general",
                "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
                "comorbidities": {"selected": ["None"], "other": ""},
                "current_medications": "None",
                "known_allergies": {"status": "No known allergies", "details": ""},
                "reason_for_consultation": "Skin rashes & excess body heat <Pitta> imbalance since 3 months"
            })
            self.assertEqual(r.status_code, 201)
            app_id = r.get_json()["appointment"]["id"]

            # Unpaid appointment cannot generate receipt
            res_unpaid = self.client.get(f"/api/payments/{app_id}/receipt.pdf?phone=9876511122")
            self.assertEqual(res_unpaid.status_code, 400)

            db.record_razorpay_order(app_id, "order_pdf_123", 600.0)
            sig = hmac.new(b"sec_pdf_123456", b"order_pdf_123|pay_test_pdf123", hashlib.sha256).hexdigest()
            res_ver = self.client.post("/api/payments/razorpay/verify", json={
                "appointment_id": app_id,
                "razorpay_order_id": "order_pdf_123",
                "razorpay_payment_id": "pay_test_pdf123",
                "razorpay_signature": sig
            })
            self.assertEqual(res_ver.status_code, 200)

            # Wrong phone rejected (403) & missing auth rejected (401)
            self.assertEqual(self.client.get(f"/api/payments/{app_id}/receipt.pdf").status_code, 401)
            self.assertEqual(self.client.get(f"/api/payments/{app_id}/receipt.pdf?phone=9999999999").status_code, 403)

            # Matching phone returns valid PDF even with XML chars in name/notes
            res_pdf = self.client.get(f"/api/payments/{app_id}/receipt.pdf?phone=9876511122")
            self.assertEqual(res_pdf.status_code, 200)
            self.assertEqual(res_pdf.headers.get("Content-Type"), "application/pdf")
            self.assertTrue(res_pdf.data.startswith(b"%PDF-"))
        finally:
            if orig_id is None:
                os.environ.pop("RAZORPAY_KEY_ID", None)
            else:
                os.environ["RAZORPAY_KEY_ID"] = orig_id
            if orig_sec is None:
                os.environ.pop("RAZORPAY_KEY_SECRET", None)
            else:
                os.environ["RAZORPAY_KEY_SECRET"] = orig_sec

    def test_16_contact_validation_rate_limit_and_csp(self):
        import server as srv
        srv.security_limiter.endpoint_counts.clear()

        # CSP allows unpkg.com in connect-src so DevTools lucide.min.js.map never blocks
        r_home = self.client.get("/")
        csp = r_home.headers.get("Content-Security-Policy", "")
        self.assertIn("https://unpkg.com", csp.split("connect-src")[1].split(";")[0])
        pp = r_home.headers.get("Permissions-Policy", "")
        self.assertIn('"https://checkout.razorpay.com"', pp)
        self.assertNotIn("'https://checkout.razorpay.com'", pp)

        # Repeated typos (400) must not prematurely exhaust valid submission rate quota (6 attempts -> still allowed)
        for _ in range(6):
            r_bad = self.client.post("/api/contact", json={
                "name": "Test User",
                "phone": "12345",
                "message": "Question about consultation"
            })
            self.assertEqual(r_bad.status_code, 400)

        # Valid inquiry still succeeds (201)
        r_ok = self.client.post("/api/contact", json={
            "name": "Meera Patel",
            "phone": "9876501234",
            "message": "Looking for online consultation timings."
        })
        self.assertEqual(r_ok.status_code, 201)
        self.assertTrue(r_ok.get_json()["success"])
        srv.security_limiter.endpoint_counts.clear()

    def test_17_patient_intake_validation_persistence_and_privacy(self):
        import server as srv
        srv.security_limiter.endpoint_counts.clear()
        base = {
            "patient_name": "Kavita Desai",
            "patient_age": 39,
            "patient_sex": "Female",
            "patient_address": "House 14, College Road\nLunawada, Mahisagar\nGujarat 389230",
            "phone": "9824501122",
            "email": "kavita@example.com",
            "language": "Gujarati",
            "consultation_mode": "Online Video Call",
            "appointment_date": self.future_date_2,
            "time_slot": "07:00 PM – 07:30 PM",
            "health_concern": "joint",
            "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
            "comorbidities": {"selected": ["None"], "other": ""},
            "current_medications": "None",
            "known_allergies": {"status": "No known allergies", "details": ""},
            "reason_for_consultation": "Chronic joint stiffness and morning fatigue for 6 months",
        }

        # Negative validation checks: missing/invalid age, sex, address, compulsory intake sections, conflicts, missing 'Other' text
        for bad_patch in (
            {"health_concern": ""},
            {"patient_age": None},
            {"patient_age": -2},
            {"patient_age": 121},
            {"patient_age": "twenty"},
            {"patient_sex": ""},
            {"patient_sex": "InvalidSex"},
            {"patient_address": "short"},
            {"past_medical_history": {"selected": [], "other": ""}},
            {"past_medical_history": {"selected": ["Diabetes", "No Previous Medical History"], "other": ""}},
            {"past_medical_history": {"selected": ["Other"], "other": ""}},
            {"comorbidities": {"selected": [], "other": ""}},
            {"comorbidities": {"selected": ["Hypertension", "None"], "other": ""}},
            {"comorbidities": {"selected": ["Other"], "other": "x"}},
            {"current_medications": ""},
            {"known_allergies": {"status": "", "details": ""}},
            {"known_allergies": {"status": "Known allergies", "details": ""}},
        ):
            srv.security_limiter.endpoint_counts.clear()
            payload = dict(base, **bad_patch)
            res_bad = self.client.post("/api/appointments", json=payload)
            self.assertEqual(res_bad.status_code, 400, f"Expected 400 for {bad_patch}, got {res_bad.status_code}")

        # Valid full intake submission
        full_payload = dict(base, **{
            "past_medical_history": {
                "selected": ["Thyroid Disorder", "Previous Surgery", "Other"],
                "other": "Appendectomy in 2018"
            },
            "comorbidities": {
                "selected": ["PCOS / PCOD", "Anemia", "Other"],
                "other": "Mild Vitamin D deficiency"
            },
            "current_medications": "Thyronorm 50mcg daily",
            "known_allergies": {"status": "Known allergies", "details": "Sulfa drugs and dust mites"},
        })
        res_ok = self.client.post("/api/appointments", json=full_payload)
        self.assertEqual(res_ok.status_code, 201)
        pub_app = res_ok.get_json()["appointment"]
        app_id = pub_app["id"]

        # Public creation response & patient lookup MUST NOT expose sensitive medical intake fields
        for secret_field in ("patient_address", "past_medical_history", "comorbidities", "current_medications", "known_allergies"):
            self.assertNotIn(secret_field, pub_app)

        res_pat = self.client.get(f"/api/appointments?id={app_id}&phone=9824501122")
        self.assertEqual(res_pat.status_code, 200)
        pat_app = res_pat.get_json()["appointments"][0]
        for secret_field in ("patient_address", "past_medical_history", "comorbidities", "current_medications", "known_allergies"):
            self.assertNotIn(secret_field, pat_app)

        # Doctor-authenticated detail + patient summary endpoints MUST expose all saved intake fields
        res_doc = self.client.get(f"/api/appointments/{app_id}", headers=self.auth_headers)
        self.assertEqual(res_doc.status_code, 200)
        doc_app = res_doc.get_json()["appointment"]
        self.assertEqual(doc_app["patient_age"], 39)
        self.assertEqual(doc_app["patient_sex"], "Female")
        self.assertIn("College Road", doc_app["patient_address"])
        self.assertIn("Appendectomy in 2018", doc_app["past_medical_history"])
        self.assertIn("PCOS / PCOD", doc_app["comorbidities"])
        self.assertIn("Thyronorm 50mcg", doc_app["current_medications"])
        self.assertIn("Sulfa drugs", doc_app["known_allergies"])

        res_patients = self.client.get("/api/admin/patients", headers=self.auth_headers)
        self.assertEqual(res_patients.status_code, 200)
        matched = [p for p in res_patients.get_json()["patients"] if "9824501122" in p["phone"]]
        self.assertTrue(matched)
        self.assertEqual(matched[0]["patient_age"], 39)
        self.assertEqual(matched[0]["patient_sex"], "Female")
        self.assertIn("Sulfa drugs", matched[0]["known_allergies"])
        srv.security_limiter.endpoint_counts.clear()

    def test_18_email_pdf_attachment_smtp465_and_pay_at_clinic(self):
        import email as py_email
        import server as srv
        srv.security_limiter.endpoint_counts.clear()
        orig_env = {k: os.environ.get(k) for k in ("RAZORPAY_KEY_ID", "RAZORPAY_KEY_SECRET", "SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASSWORD")}
        orig_policy = db.get_settings().get("payment_policy", "required_all")
        try:
            os.environ["RAZORPAY_KEY_ID"] = "rzp_test_e2e123"
            os.environ["RAZORPAY_KEY_SECRET"] = "e2e_secret_987"
            os.environ["SMTP_HOST"] = "smtp.gmail.com"
            os.environ["SMTP_PORT"] = "465"
            os.environ["SMTP_USER"] = "sender@example.com"
            os.environ["SMTP_PASSWORD"] = "app-pass-465"

            # 1. Online Paid Booking -> attaches PDF receipt, uses SMTP_SSL on port 465, logs SENT
            r_on = self._create_helper_appointment(mode="online", date_val=self.future_date_3, time_slot="04:30 PM – 05:00 PM")
            self.assertEqual(r_on.status_code, 201)
            app_on = r_on.get_json()["appointment"]["id"]
            db.record_razorpay_order(app_on, "order_e2e_465", 600.0)
            sig = hmac.new(b"e2e_secret_987", b"order_e2e_465|pay_e2e_465", hashlib.sha256).hexdigest()

            mock_ssl_smtp = MagicMock()
            with patch("server.smtplib.SMTP_SSL", return_value=mock_ssl_smtp):
                res_ver = self.client.post("/api/payments/razorpay/verify", json={
                    "appointment_id": app_on,
                    "razorpay_order_id": "order_e2e_465",
                    "razorpay_payment_id": "pay_e2e_465",
                    "razorpay_signature": sig
                })
            self.assertEqual(res_ver.status_code, 200)
            vdata = res_ver.get_json()
            self.assertTrue(vdata["email_status"]["doctor_sent"])
            self.assertTrue(vdata["email_status"]["patient_sent"])
            self.assertEqual(mock_ssl_smtp.sendmail.call_count, 2)

            patient_msg = py_email.message_from_string(mock_ssl_smtp.sendmail.call_args_list[1][0][2])
            att_parts = [p for p in patient_msg.walk() if p.get_content_type() == "application/pdf"]
            self.assertEqual(len(att_parts), 1, "Patient confirmation email must attach official PDF receipt")
            self.assertTrue(att_parts[0].get_payload(decode=True).startswith(b"%PDF-"))
            self.assertEqual(att_parts[0].get_filename(), f"Receipt_{app_on}.pdf")

            # Email logs endpoint returns SENT entries for doctor
            logs_res = self.client.get(f"/api/admin/email-logs?appointment_id={app_on}", headers=self.auth_headers)
            self.assertEqual(logs_res.status_code, 200)
            logs_data = logs_res.get_json()
            self.assertEqual(logs_data["count"], 2)
            self.assertTrue(all(x["status"] == "SENT" for x in logs_data["email_logs"]))

            # HTML invoice endpoint succeeds with phone check
            inv_ok = self.client.get(f"/api/payments/{app_on}/invoice?phone=9824011223")
            self.assertEqual(inv_ok.status_code, 200)
            self.assertIn(b"PAID &amp; CONFIRMED", inv_ok.data)

            # 2. Pay-at-clinic policy -> clinic slip email links to /invoice (not broken 400 receipt.pdf)
            db.update_settings({"payment_policy": "online_required_clinic_optional"})
            r_cl = self._create_helper_appointment(mode="clinic", date_val=self.future_date_3, time_slot="05:00 PM – 05:30 PM")
            self.assertEqual(r_cl.status_code, 201)
            self.assertTrue(r_cl.get_json()["allow_pay_at_clinic"])
            app_cl = r_cl.get_json()["appointment"]["id"]

            mock_ssl_clinic = MagicMock()
            with patch("server.smtplib.SMTP_SSL", return_value=mock_ssl_clinic):
                res_cl = self.client.post("/api/payments/pay-at-clinic", json={"appointment_id": app_cl})
            self.assertEqual(res_cl.status_code, 200)
            self.assertTrue(res_cl.get_json()["email_status"]["patient_sent"])
            cl_msg = py_email.message_from_string(mock_ssl_clinic.sendmail.call_args_list[1][0][2])
            self.assertEqual([p for p in cl_msg.walk() if p.get_content_type() == "application/pdf"], [])
            cl_html = [p.get_payload(decode=True).decode("utf-8") for p in cl_msg.walk() if p.get_content_type() == "text/html"][0]
            self.assertIn(f"/api/payments/{app_cl}/invoice", cl_html)
            self.assertNotIn("/receipt.pdf", cl_html)

            inv_cl = self.client.get(f"/api/payments/{app_cl}/invoice?phone=9824011223")
            self.assertEqual(inv_cl.status_code, 200)
            self.assertIn(b"IN-PERSON (PAY AT CLINIC)", inv_cl.data)

            # 3. Contact enquiry dispatches doctor email
            mock_ssl_contact = MagicMock()
            with patch("server.smtplib.SMTP_SSL", return_value=mock_ssl_contact):
                r_c = self.client.post("/api/contact", json={
                    "name": "Contact E2E",
                    "phone": "9876543210",
                    "email": "ce2e@example.com",
                    "message": "Testing contact email delivery end to end."
                })
            self.assertEqual(r_c.status_code, 201)
            self.assertEqual(mock_ssl_contact.sendmail.call_count, 1)
        finally:
            db.update_settings({"payment_policy": orig_policy})
            for k, v in orig_env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
            srv.security_limiter.endpoint_counts.clear()

    def test_19_payment_replay_and_state_transition_hardening(self):
        """Verify cross-appointment replay, missing order_id, PII redaction, and 409 guards."""
        import hashlib
        import hmac
        from datetime import datetime, timedelta
        import server as srv

        orig_env = {
            k: os.environ.get(k)
            for k in ("RAZORPAY_KEY_ID", "RAZORPAY_KEY_SECRET")
        }
        orig_policy = db.get_settings().get("payment_policy", "required_all")
        try:
            srv.security_limiter.endpoint_counts.clear()
            os.environ["RAZORPAY_KEY_ID"] = "rzp_test_sec19"
            os.environ["RAZORPAY_KEY_SECRET"] = "sec19_secret_key"
            db.update_settings({"payment_policy": "required_all"})

            date_sec19 = (datetime.strptime(self.future_date_3, "%Y-%m-%d") + timedelta(days=7)).strftime("%Y-%m-%d")

            r_a = self._create_helper_appointment(
                mode="online",
                date_val=date_sec19,
                time_slot="07:30 PM – 08:00 PM",
            )
            self.assertEqual(r_a.status_code, 201, r_a.get_data(as_text=True))
            apt_a = r_a.get_json()["appointment"]["id"]

            r_b = self._create_helper_appointment(
                mode="online",
                date_val=date_sec19,
                time_slot="08:00 PM – 08:30 PM",
            )
            self.assertEqual(r_b.status_code, 201, r_b.get_data(as_text=True))
            apt_b = r_b.get_json()["appointment"]["id"]

            # 1. Verify before create-order (empty stored_order_id) must reject with 400
            sig_missing_order = hmac.new(
                b"sec19_secret_key",
                b"order_forged_19|pay_test_forged_19",
                hashlib.sha256,
            ).hexdigest()
            r_no_order = self.client.post("/api/payments/razorpay/verify", json={
                "appointment_id": apt_b,
                "razorpay_order_id": "order_forged_19",
                "razorpay_payment_id": "pay_test_forged_19",
                "razorpay_signature": sig_missing_order,
            })
            self.assertEqual(r_no_order.status_code, 400)

            # 2. Create order and verify Appointment A cleanly
            mock_rzp = MagicMock()
            mock_rzp.order.create.return_value = {
                "id": "order_sec19_a",
                "amount": 60000,
                "currency": "INR",
            }
            with patch("razorpay.Client", return_value=mock_rzp):
                r_ord_a = self.client.post("/api/payments/razorpay/create-order", json={
                    "appointment_id": apt_a,
                })
            self.assertEqual(r_ord_a.status_code, 200)

            sig_a = hmac.new(
                b"sec19_secret_key",
                b"order_sec19_a|pay_test_sec19_a",
                hashlib.sha256,
            ).hexdigest()
            r_ver_a = self.client.post("/api/payments/razorpay/verify", json={
                "appointment_id": apt_a,
                "razorpay_order_id": "order_sec19_a",
                "razorpay_payment_id": "pay_test_sec19_a",
                "razorpay_signature": sig_a,
            })
            self.assertEqual(r_ver_a.status_code, 200)
            self.assertEqual(r_ver_a.get_json()["appointment"]["status"], "Confirmed")

            # 3. Duplicate verify retry must redact sensitive medical intake fields
            r_dup_a = self.client.post("/api/payments/razorpay/verify", json={
                "appointment_id": apt_a,
                "razorpay_order_id": "order_sec19_a",
                "razorpay_payment_id": "pay_test_sec19_a",
                "razorpay_signature": sig_a,
            })
            self.assertEqual(r_dup_a.status_code, 200)
            dup_json = r_dup_a.get_json()
            self.assertTrue(dup_json.get("already_verified"))
            self.assertNotIn("patient_address", dup_json["appointment"])
            self.assertNotIn("known_allergies", dup_json["appointment"])

            # 4. Cross-appointment payment replay using A's payment_id on B must fail with 409
            mock_rzp.order.create.return_value = {
                "id": "order_sec19_b",
                "amount": 60000,
                "currency": "INR",
            }
            with patch("razorpay.Client", return_value=mock_rzp):
                r_ord_b = self.client.post("/api/payments/razorpay/create-order", json={
                    "appointment_id": apt_b,
                })
            self.assertEqual(r_ord_b.status_code, 200)

            sig_replay = hmac.new(
                b"sec19_secret_key",
                b"order_sec19_b|pay_test_sec19_a",
                hashlib.sha256,
            ).hexdigest()
            r_replay = self.client.post("/api/payments/razorpay/verify", json={
                "appointment_id": apt_b,
                "razorpay_order_id": "order_sec19_b",
                "razorpay_payment_id": "pay_test_sec19_a",
                "razorpay_signature": sig_replay,
            })
            self.assertEqual(r_replay.status_code, 409)
            self.assertNotEqual(db.get_appointment(apt_b)["status"], "Confirmed")

            # 5. Cancel / fail / pay-at-clinic against confirmed Appointment A must return 409
            r_can = self.client.post("/api/payments/razorpay/cancelled", json={"appointment_id": apt_a})
            self.assertEqual(r_can.status_code, 409)
            r_fail = self.client.post("/api/payments/razorpay/failed", json={
                "appointment_id": apt_a,
                "error_description": "Spoofed fail",
            })
            self.assertEqual(r_fail.status_code, 409)
            r_clinic = self.client.post("/api/payments/pay-at-clinic", json={
                "appointment_id": apt_a,
                "phone": "9824011223",
            })
            self.assertEqual(r_clinic.status_code, 409)
            self.assertEqual(db.get_appointment(apt_a)["status"], "Confirmed")
        finally:
            db.update_settings({"payment_policy": orig_policy})
            for k, v in orig_env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
            srv.security_limiter.endpoint_counts.clear()

    def test_20_patient_feedback_submission_and_approval(self):
        """Verify short/any-length patient review publishes with consent and admin can moderate/hide/delete."""
        import server as srv
        srv.security_limiter.endpoint_counts.clear()

        # 1. Submission without consent is rejected
        r_bad = self.client.post("/api/testimonials", json={
            "patient_name": "Rakesh Patel",
            "consultation_type": "Online Video Consultation",
            "health_focus": "Digestive Health",
            "message": "Good",
            "consent_given": False,
        })
        self.assertEqual(r_bad.status_code, 400)

        # 2. Short feedback (e.g. 2-4 chars) with consent publishes immediately
        r_ok = self.client.post("/api/testimonials", json={
            "patient_name": "Rakesh Patel",
            "phone": "9824011223",
            "consultation_type": "Online Video Consultation",
            "health_focus": "Digestive Health",
            "rating": 5,
            "message": "Ok",
            "consent_given": True,
        })
        self.assertEqual(r_ok.status_code, 201)
        tid = r_ok.get_json()["testimonial_id"]
        self.assertEqual(r_ok.get_json()["status"], "APPROVED")

        # 3. Appears immediately on GET /api/testimonials without private phone
        r_pub = self.client.get("/api/testimonials")
        self.assertEqual(r_pub.status_code, 200)
        matched = [t for t in r_pub.get_json()["testimonials"] if t["id"] == tid]
        self.assertEqual(len(matched), 1)
        self.assertNotIn("phone", matched[0])
        self.assertNotIn("patient_name", matched[0])
        self.assertEqual(matched[0]["rating"], 5)
        self.assertEqual(matched[0]["message"], "Ok")

        # 4. Admin listing requires auth and can hide/reject
        self.assertEqual(self.client.get("/api/admin/testimonials").status_code, 401)
        r_adm = self.client.get("/api/admin/testimonials", headers=self.auth_headers)
        self.assertEqual(r_adm.status_code, 200)
        self.assertTrue(any(t["id"] == tid for t in r_adm.get_json()["testimonials"]))

        r_hide = self.client.patch(
            f"/api/admin/testimonials/{tid}",
            headers=self.auth_headers,
            json={"status": "REJECTED"},
        )
        self.assertEqual(r_hide.status_code, 200)
        r_pub_hidden = self.client.get("/api/testimonials")
        self.assertFalse(any(t["id"] == tid for t in r_pub_hidden.get_json()["testimonials"]))

        # 5. Cleanup delete works
        r_del = self.client.delete(f"/api/admin/testimonials/{tid}", headers=self.auth_headers)
        self.assertEqual(r_del.status_code, 200)

    def test_21_feedback_banned_words_moderation(self):
        """Verify profanity/spam URLs are blocked on submit and display while normal clinical words pass."""
        import server as srv
        srv.security_limiter.endpoint_counts.clear()

        # 1. Profanity / Hinglish abuse / URL spam rejected on POST
        for bad_msg in ("This is bullshit", "very chutiya behavior", "Visit https://spam.example.com/promo now"):
            r_bad = self.client.post("/api/testimonials", json={
                "patient_name": "Test User",
                "consultation_type": "Online Video Consultation",
                "health_focus": "General Ayurvedic Consultation",
                "message": bad_msg,
                "consent_given": True,
            })
            self.assertEqual(r_bad.status_code, 400, f"Should reject banned content: {bad_msg}")

        # 2. Normal words containing innocent substrings (e.g., classical assessment, compassion) are NOT false-flagged
        r_good = self.client.post("/api/testimonials", json={
            "patient_name": "Ananya",
            "consultation_type": "Online Video Consultation",
            "health_focus": "General Ayurvedic Consultation",
            "message": "Dr. Apkesha explained classical assessment with compassion.",
            "consent_given": True,
        })
        self.assertEqual(r_good.status_code, 201)
        good_id = r_good.get_json()["testimonial_id"]

        # 3. Direct DB entry with a banned word must never surface in GET /api/testimonials
        bad_id = db.create_testimonial(
            patient_name="Hidden Troll",
            phone="",
            consultation_type="Online Video Consultation",
            health_focus="General Ayurvedic Consultation",
            rating=1,
            message="Total idiot advice",
            consent_given=True,
            status="APPROVED",
        )
        r_pub = self.client.get("/api/testimonials")
        self.assertEqual(r_pub.status_code, 200)
        pub_ids = {t["id"] for t in r_pub.get_json()["testimonials"]}
        self.assertIn(good_id, pub_ids)
        self.assertNotIn(bad_id, pub_ids)

        db.delete_testimonial(good_id)
        db.delete_testimonial(bad_id)

    def test_22_next_available_slots_endpoint(self):
        """Verify GET /api/slots/next returns earliest non-PII online/clinic slots."""
        res = self.client.get("/api/slots/next")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data.get("success"))
        self.assertIn("today", data)
        if data.get("next_online"):
            self.assertIn("date", data["next_online"])
            self.assertIn("time_slot", data["next_online"])
            self.assertIn("start_time", data["next_online"])
            self.assertNotIn("patient_name", data["next_online"])
        if data.get("next_clinic"):
            self.assertIn("date", data["next_clinic"])
            self.assertNotIn("patient_name", data["next_clinic"])

    def test_23_security_hardening_regressions(self):
        """Verify security hardening: no client ID injection, redacted /api/health, no create-order PII leak, assessment bounds, and username lockout."""
        # 1. /api/health must not expose internal diagnostics to unauthenticated callers
        h_pub = self.client.get("/api/health").get_json()
        self.assertNotIn("init_error", h_pub)
        self.assertNotIn("admin_rejected_weak_default", h_pub)
        self.assertNotIn("database_placeholder_detected", h_pub)

        # 2. Client-supplied appointment ID must be ignored
        future_date = (db.now_ist() + timedelta(days=3)).strftime("%Y-%m-%d")
        r_book = self.client.post("/api/appointments", json={
            "id": "AP-ATTACKER-1",
            "patient_name": "Security Test Patient",
            "patient_age": 30,
            "patient_sex": "Female",
            "phone": "9824509988",
            "patient_address": "12 Gandhi Road, Lunawada, Mahisagar, Gujarat 389230",
            "consultation_mode": "Online Video Call",
            "appointment_date": future_date,
            "time_slot": "09:00 AM – 09:30 AM",
            "health_concern": "general",
            "past_medical_history": {"selected": ["No Previous Medical History"], "other": ""},
            "comorbidities": {"selected": ["None"], "other": ""},
            "current_medications": "None",
            "known_allergies": {"status": "No known allergies", "details": ""},
            "reason_for_consultation": "Testing server-generated appointment IDs.",
        })
        self.assertEqual(r_book.status_code, 201)
        created_id = r_book.get_json()["appointment"]["id"]
        self.assertNotEqual(created_id, "AP-ATTACKER-1")
        self.assertTrue(created_id.startswith("AP-"))

        # 3. Unauthenticated create-order must not leak patient prefill PII
        os.environ["RAZORPAY_KEY_ID"] = "rzp_test_sec123"
        os.environ["RAZORPAY_KEY_SECRET"] = "sec_secret_123"
        class _FakeRzpOrder:
            def create(self, data=None):
                return {"id": "order_sec_test_1"}
        class _FakeRzpClient:
            order = _FakeRzpOrder()
        with patch("server.get_razorpay_client", return_value=(_FakeRzpClient(), "rzp_test_sec123", "sec_secret_123")):
            r_ord = self.client.post("/api/payments/razorpay/create-order", json={"appointment_id": created_id})
        self.assertEqual(r_ord.status_code, 200)
        self.assertNotIn("prefill", r_ord.get_json())

        # 4. Oversized assessment payload rejected
        r_asm = self.client.post("/api/assessments", json={
            "type": "prakriti",
            "results": {"blob": "x" * 20000}
        })
        self.assertEqual(r_asm.status_code, 400)

        # 5. X-Forwarded-For spoofing cannot bypass login lockout for a username
        security_limiter.login_attempts.clear()
        for idx in range(7):
            r_fail = self.client.post(
                "/api/auth/login",
                json={"username": "test_doctor", "password": "wrong_password"},
                headers={"X-Forwarded-For": f"10.0.0.{idx + 10}"}
            )
            self.assertEqual(r_fail.status_code, 401)
        r_locked = self.client.post(
            "/api/auth/login",
            json={"username": "test_doctor", "password": "wrong_password"},
            headers={"X-Forwarded-For": "10.0.0.99"}
        )
        self.assertEqual(r_locked.status_code, 429)
        security_limiter.login_attempts.clear()


if __name__ == "__main__":
    unittest.main(verbosity=2)
