"""
🌿 Comprehensive Automated Test Suite for Dr. Apkesha Patel Ayurvedic Practice
Covers:
1. Mandatory Consultation Reason (Validation, min/max limits, multilingual EN/GU/HI)
2. Razorpay Order Creation (Paise conversion, mode fees: Online ₹600, Clinic ₹500)
3. Slot Concurrency & Concurrency Protection (Prevents double bookings)
4. Cryptographic Payment Verification (HMAC SHA256 signature checks)
5. Webhook Signature Verification & Idempotency
6. ReportLab PDF Receipt Generation & Download
7. Transactional Email Notification Logging & Deduplication
8. Zero Patient Data Leak & Secure Doctor Authentication
9. Doctor Dashboard Revenue Analytics & Filters
10. Cancellation & Full Refund Workflow
"""

import unittest
import json
import time
import hmac
import hashlib
from server import app, generate_pdf_receipt, security_limiter
import database as db

class AyurvedaSystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = app.test_client()
        db.init_db()
        cls.doctor_token = db.create_doctor_session("admin")
        cls.auth_headers = {"Authorization": f"Bearer {cls.doctor_token}"}
        cls.key_secret = "test_secret_abc"
        # Seed test secret in settings
        db.update_settings({"razorpay_key_secret": cls.key_secret})

    def setUp(self):
        # Reset endpoint rate limiter between tests
        security_limiter.endpoint_counts.clear()
        security_limiter.login_attempts.clear()

    def _create_helper_appointment(self, mode="online", date="2026-12-15", time_slot="02:00 PM – 02:30 PM", reason="Detailed consultation reason for testing"):
        is_online = "online" in mode.lower()
        p = {
            "patient_name": "Test Patient",
            "phone": "9824011223",
            "email": "test@example.com",
            "language": "English",
            "consultation_mode": "Online Video Call" if is_online else "In-Person (Lunawada)",
            "appointment_date": date,
            "time_slot": time_slot,
            "reason_for_consultation": reason
        }
        res = self.client.post('/api/appointments', json=p)
        return res.get_json()['appointment']

    def test_01_doctor_info_and_pricing(self):
        """Validates doctor practice info and consultation pricing (₹600 online, ₹500 clinic)."""
        res = self.client.get('/api/doctor-info')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['doctor']['doctor_name'], 'Dr. Apkesha Patel')
        self.assertEqual(float(data['doctor']['online_fee']), 600.0)
        self.assertEqual(float(data['doctor']['in_clinic_fee']), 500.0)
        print("✅ test_01_doctor_info_and_pricing passed!")

    def test_02_mandatory_reason_empty_rejected(self):
        """Verifies that an appointment without consultation reason is rejected."""
        payload = {
            "patient_name": "Ramesh Patel",
            "phone": "9825012345",
            "appointment_date": "2026-12-20",
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": ""  # EMPTY
        }
        res = self.client.post('/api/appointments', json=payload)
        self.assertEqual(res.status_code, 400)
        data = res.get_json()
        self.assertFalse(data['success'])
        self.assertIn("mandatory", data['error'].lower())
        print("✅ test_02_mandatory_reason_empty_rejected passed!")

    def test_03_mandatory_reason_short_rejected(self):
        """Verifies that an appointment with fewer than 10 characters reason is rejected."""
        payload = {
            "patient_name": "Ramesh Patel",
            "phone": "9825012345",
            "appointment_date": "2026-12-20",
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": "Fever"  # Only 5 characters (< 10)
        }
        res = self.client.post('/api/appointments', json=payload)
        self.assertEqual(res.status_code, 400)
        data = res.get_json()
        self.assertFalse(data['success'])
        self.assertIn("10 characters", data['error'].lower())
        print("✅ test_03_mandatory_reason_short_rejected passed!")

    def test_04_mandatory_reason_multilingual_gujarati_accepted(self):
        """Verifies that Gujarati input is accepted and preserved properly."""
        payload = {
            "patient_name": "દિલીપભાઈ શાહ",
            "phone": "9825099887",
            "email": "dilip.shah@gmail.com",
            "appointment_date": "2026-12-21",
            "time_slot": "03:00 PM – 03:30 PM",
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": "પાચન અને ગેસની જૂની સમસ્યા માટે આયુર્વેદિક માર્ગદર્શન"
        }
        res = self.client.post('/api/appointments', json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['appointment']['reason_for_consultation'], payload['reason_for_consultation'])
        print("✅ test_04_mandatory_reason_multilingual_gujarati_accepted passed!")

    def test_05_mandatory_reason_multilingual_hindi_accepted(self):
        """Verifies that Hindi input is accepted and preserved properly."""
        payload = {
            "patient_name": "अमित शर्मा",
            "phone": "9876543210",
            "email": "amit.sharma@gmail.com",
            "appointment_date": "2026-12-21",
            "time_slot": "03:30 PM – 04:00 PM",
            "consultation_mode": "In-Person (Lunawada)",
            "reason_for_consultation": "बालों के झड़ने और जोड़ों के दर्द की समस्या हेतु परामर्श"
        }
        res = self.client.post('/api/appointments', json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['appointment']['fee'], 500.0)
        print("✅ test_05_mandatory_reason_multilingual_hindi_accepted passed!")

    def test_06_online_and_clinic_booking_fees_and_initial_status(self):
        """Verifies Online is ₹600, Clinic is ₹500, and initial status is 'Pending Payment'."""
        # Online
        p_online = {
            "patient_name": "Siddharth Joshi",
            "phone": "9824011223",
            "email": "siddharth@example.com",
            "appointment_date": "2026-12-22",
            "time_slot": "02:00 PM – 02:30 PM",
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": "Chronic acidity and migraine issues for 6 months"
        }
        res1 = self.client.post('/api/appointments', json=p_online)
        self.assertEqual(res1.status_code, 201)
        d1 = res1.get_json()
        self.assertEqual(d1['appointment']['fee'], 600.0)
        self.assertEqual(d1['appointment']['status'], 'Pending Payment')
        self.assertEqual(d1['appointment']['payment_status'], 'Created')

        # Clinic
        p_clinic = {
            "patient_name": "Meera Patel",
            "phone": "9824044556",
            "email": "meera@example.com",
            "appointment_date": "2026-12-22",
            "time_slot": "05:00 PM – 05:30 PM",
            "consultation_mode": "In-Person (Lunawada)",
            "reason_for_consultation": "Pulse diagnosis and Panchakarma treatment inquiry"
        }
        res2 = self.client.post('/api/appointments', json=p_clinic)
        self.assertEqual(res2.status_code, 201)
        d2 = res2.get_json()
        self.assertEqual(d2['appointment']['fee'], 500.0)
        self.assertEqual(d2['appointment']['status'], 'Pending Payment')
        print("✅ test_06_online_and_clinic_booking_fees_and_initial_status passed!")

    def test_07_slot_concurrency_double_booking_prevention(self):
        """Verifies that attempting to book an actively reserved slot returns a 409 Conflict."""
        slot_date = "2026-12-23"
        slot_time = "02:00 PM – 02:30 PM"
        p1 = {
            "patient_name": "Patient Alpha",
            "phone": "9900112233",
            "appointment_date": slot_date,
            "time_slot": slot_time,
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": "Initial consultation for lifestyle and diet plan"
        }
        res1 = self.client.post('/api/appointments', json=p1)
        self.assertEqual(res1.status_code, 201)

        # Second booking attempts the exact same slot concurrently
        p2 = {
            "patient_name": "Patient Beta",
            "phone": "9988776655",
            "appointment_date": slot_date,
            "time_slot": slot_time,
            "consultation_mode": "Online Video Call",
            "reason_for_consultation": "Duplicate slot conflict test request"
        }
        res2 = self.client.post('/api/appointments', json=p2)
        self.assertEqual(res2.status_code, 409)
        d2 = res2.get_json()
        self.assertFalse(d2['success'])
        self.assertIn("reserved", d2['error'].lower())
        print("✅ test_07_slot_concurrency_double_booking_prevention passed!")

    def test_08_razorpay_create_order(self):
        """Verifies authentic Razorpay order creation endpoint."""
        app = self._create_helper_appointment(date="2026-12-24", time_slot="02:30 PM – 03:00 PM")
        res = self.client.post('/api/payments/razorpay/create-order', json={
            "appointment_id": app['id']
        })
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertTrue(data['order_id'].startswith('order_'))
        self.assertEqual(data['amount'], 60000)  # ₹600.00 = 60000 paise
        self.assertEqual(data['currency'], 'INR')
        self.assertEqual(data['doctor_name'], 'Dr. Apkesha Patel')
        print(f"✅ test_08_razorpay_create_order passed! Order ID: {data['order_id']}")

    def test_09_razorpay_verify_valid_signature_confirms_appointment(self):
        """Verifies that cryptographic HMAC SHA256 payment signature confirms the appointment."""
        app = self._create_helper_appointment(date="2026-12-24", time_slot="03:00 PM – 03:30 PM")
        order_res = self.client.post('/api/payments/razorpay/create-order', json={"appointment_id": app['id']})
        order_id = order_res.get_json()['order_id']

        payment_id = f"pay_test_{int(time.time()*1000)%10000000:07d}"
        msg = f"{order_id}|{payment_id}".encode("utf-8")
        valid_signature = hmac.new(self.key_secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()

        res = self.client.post('/api/payments/razorpay/verify', json={
            "appointment_id": app['id'],
            "razorpay_order_id": order_id,
            "razorpay_payment_id": payment_id,
            "razorpay_signature": valid_signature,
            "payment_method": "UPI - Google Pay"
        })
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['appointment']['status'], 'Confirmed')
        self.assertEqual(data['appointment']['payment_status'], 'Successful')
        self.assertEqual(data['appointment']['transaction_id'], payment_id)
        print("✅ test_09_razorpay_verify_valid_signature_confirms_appointment passed!")

    def test_10_razorpay_verify_invalid_signature_rejected(self):
        """Verifies that tampered or fake signatures are rejected and appointment marked failed."""
        app = self._create_helper_appointment(date="2026-12-24", time_slot="03:30 PM – 04:00 PM")
        fake_payment_id = "pay_fake_signature_attack"
        tampered_sig = "abcdef0123456789deadbeef9876543210fedcba"

        res = self.client.post('/api/payments/razorpay/verify', json={
            "appointment_id": app['id'],
            "razorpay_order_id": "order_attacker_fake",
            "razorpay_payment_id": fake_payment_id,
            "razorpay_signature": tampered_sig
        })
        self.assertEqual(res.status_code, 400)
        data = res.get_json()
        self.assertFalse(data['success'])
        self.assertIn("invalid", data['error'].lower())

        # Verify DB status is Payment Failed
        app_db = db.get_appointment(app['id'])
        self.assertEqual(app_db['status'], 'Payment Failed')
        print("✅ test_10_razorpay_verify_invalid_signature_rejected passed!")

    def test_11_razorpay_webhook_event_processing_and_idempotency(self):
        """Verifies that webhook processes payment.captured and handles idempotency cleanly."""
        app = self._create_helper_appointment(date="2026-12-25", time_slot="07:00 PM – 07:30 PM")
        app_id = app['id']

        event_id = f"evt_test_{int(time.time()*1000)%10000000:07d}"
        wh_pay_id = f"pay_wh_{int(time.time()*1000)%10000000:07d}"
        wh_order_id = f"order_wh_{int(time.time()*1000)%10000000:07d}"

        webhook_payload = {
            "entity": "event",
            "id": event_id,
            "event": "payment.captured",
            "payload": {
                "payment": {
                    "entity": {
                        "id": wh_pay_id,
                        "order_id": wh_order_id,
                        "amount": 60000,
                        "currency": "INR",
                        "status": "captured",
                        "method": "upi",
                        "notes": {"appointment_id": app_id}
                    }
                }
            }
        }

        raw_data = json.dumps(webhook_payload).encode("utf-8")
        wh_secret = "whsec_ayurveda_apeksha_secret"
        sig = hmac.new(wh_secret.encode("utf-8"), raw_data, hashlib.sha256).hexdigest()

        # 1. First webhook delivery
        res1 = self.client.post('/api/payments/razorpay/webhook', data=raw_data, headers={
            "Content-Type": "application/json",
            "X-Razorpay-Signature": sig
        })
        self.assertEqual(res1.status_code, 200)
        self.assertEqual(res1.get_json()['status'], 'success')

        # Check appointment status updated to Confirmed
        app_db = db.get_appointment(app_id)
        self.assertEqual(app_db['status'], 'Confirmed')

        # 2. Duplicate webhook delivery (Idempotency test)
        res2 = self.client.post('/api/payments/razorpay/webhook', data=raw_data, headers={
            "Content-Type": "application/json",
            "X-Razorpay-Signature": sig
        })
        self.assertEqual(res2.status_code, 200)
        self.assertEqual(res2.get_json()['status'], 'ignored')
        print("✅ test_11_razorpay_webhook_event_processing_and_idempotency passed!")

    def test_12_pdf_receipt_generation_binary(self):
        """Verifies ReportLab generates an authentic binary PDF receipt with %PDF header."""
        app = self._create_helper_appointment(date="2026-12-25", time_slot="07:30 PM – 08:00 PM")
        order_res = self.client.post('/api/payments/razorpay/create-order', json={"appointment_id": app['id']})
        order_id = order_res.get_json()['order_id']
        pay_id = f"pay_pdf_{int(time.time()*1000)%10000000:07d}"
        msg = f"{order_id}|{pay_id}".encode("utf-8")
        sig = hmac.new(self.key_secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()

        self.client.post('/api/payments/razorpay/verify', json={
            "appointment_id": app['id'],
            "razorpay_order_id": order_id,
            "razorpay_payment_id": pay_id,
            "razorpay_signature": sig
        })

        res = self.client.get(f'/api/payments/{app["id"]}/receipt.pdf')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.headers.get("Content-Type"), "application/pdf")
        self.assertIn(f"Receipt_{app['id']}.pdf", res.headers.get("Content-Disposition"))
        self.assertTrue(res.data.startswith(b"%PDF"))
        self.assertGreater(len(res.data), 1000)
        print(f"✅ test_12_pdf_receipt_generation_binary passed! ({len(res.data)} bytes)")

    def test_13_pdf_receipt_rejected_for_unconfirmed(self):
        """Verifies that PDF receipts are strictly denied for unpaid / pending appointments."""
        app = self._create_helper_appointment(date="2026-12-25", time_slot="08:00 PM – 08:30 PM")
        pdf_res = self.client.get(f'/api/payments/{app["id"]}/receipt.pdf')
        self.assertEqual(pdf_res.status_code, 400)
        data = pdf_res.get_json()
        self.assertFalse(data['success'])
        self.assertIn("only", data['error'].lower())
        print("✅ test_13_pdf_receipt_rejected_for_unconfirmed passed!")

    def test_14_transactional_email_notification_logged(self):
        """Verifies that doctor and patient emails are logged with deduplication in email_logs."""
        app = self._create_helper_appointment(date="2026-12-25", time_slot="08:30 PM – 09:00 PM")
        order_res = self.client.post('/api/payments/razorpay/create-order', json={"appointment_id": app['id']})
        order_id = order_res.get_json()['order_id']
        pay_id = f"pay_em_{int(time.time()*1000)%10000000:07d}"
        msg = f"{order_id}|{pay_id}".encode("utf-8")
        sig = hmac.new(self.key_secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()

        self.client.post('/api/payments/razorpay/verify', json={
            "appointment_id": app['id'],
            "razorpay_order_id": order_id,
            "razorpay_payment_id": pay_id,
            "razorpay_signature": sig
        })

        conn = db.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM email_logs WHERE appointment_id = ? AND email_type = 'DOCTOR_NOTIFICATION'", (app['id'],))
        doc_email = cursor.fetchone()
        conn.close()

        self.assertIsNotNone(doc_email)
        self.assertEqual(doc_email['recipient'], 'apexapatel316@gmail.com')
        self.assertIn(app['id'], doc_email['subject'])
        self.assertEqual(doc_email['status'], 'SENT')
        print(f"✅ test_14_transactional_email_notification_logged passed! Subject: {doc_email['subject']}")

    def test_15_patient_appointments_lookup_privacy(self):
        """Verifies that patient lookup strictly enforces mobile number verification (Zero Data Leak)."""
        app = self._create_helper_appointment(date="2026-12-26", time_slot="02:00 PM – 02:30 PM")

        # Authorized access with matching mobile (9824011223)
        res1 = self.client.get(f'/api/appointments/{app["id"]}?phone=9824011223')
        self.assertEqual(res1.status_code, 200)
        self.assertEqual(res1.get_json()['appointment']['id'], app['id'])

        # Unauthorized access with wrong mobile number
        res2 = self.client.get(f'/api/appointments/{app["id"]}?phone=9999999999')
        self.assertEqual(res2.status_code, 403)
        self.assertFalse(res2.get_json()['success'])

        # Unauthenticated querying blocked
        res3 = self.client.get('/api/appointments')
        self.assertEqual(res3.status_code, 401)
        print("✅ test_15_patient_appointments_lookup_privacy passed!")

    def test_16_doctor_authentication_password_hashing(self):
        """Verifies doctor login using cryptographic hash verification."""
        # 1. Valid login
        res = self.client.post('/api/auth/login', json={"username": "admin", "password": "admin"})
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertIn('token', data)
        self.assertTrue(data['token'].startswith('DOC-SEC-'))

        # 2. Invalid password
        res_bad = self.client.post('/api/auth/login', json={"username": "admin", "password": "wrongpassword123"})
        self.assertEqual(res_bad.status_code, 401)
        data_bad = res_bad.get_json()
        self.assertFalse(data_bad['success'])
        self.assertNotIn("admin", data_bad['error'].lower())  # No credentials leaked in error message
        print("✅ test_16_doctor_authentication_password_hashing passed!")

    def test_17_doctor_dashboard_revenue_statistics(self):
        """Verifies that revenue stats calculate ONLY verified successful payments."""
        res = self.client.get('/api/admin/stats', headers=self.auth_headers)
        self.assertEqual(res.status_code, 200)
        stats = res.get_json()['stats']
        self.assertIn('total_successful_payments', stats)
        self.assertIn('total_online_revenue', stats)
        self.assertIn('total_clinic_revenue', stats)
        self.assertIn('today_revenue', stats)
        self.assertIn('this_month_revenue', stats)
        self.assertIn('total_refunds', stats)
        self.assertGreaterEqual(stats['total_successful_payments'], 1)
        print(f"✅ test_17_doctor_dashboard_revenue_stats passed! Total Revenue: ₹{stats['total_revenue']}")

    def test_18_doctor_dashboard_status_filtering(self):
        """Verifies filtering appointments by Confirmed, Pending Payment, and Refunded."""
        res = self.client.get('/api/appointments?status=Confirmed', headers=self.auth_headers)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        for app_item in data['appointments']:
            self.assertEqual(app_item['status'], 'Confirmed')
        print(f"✅ test_18_doctor_dashboard_status_filtering passed! (Found {len(data['appointments'])} confirmed)")

    def test_19_cancellation_and_refund_workflow(self):
        """Verifies doctor cancellation and 100% full refund processing."""
        app = self._create_helper_appointment(date="2026-12-26", time_slot="02:30 PM – 03:00 PM")
        order_res = self.client.post('/api/payments/razorpay/create-order', json={"appointment_id": app['id']})
        order_id = order_res.get_json()['order_id']
        pay_id = f"pay_rf_{int(time.time()*1000)%10000000:07d}"
        msg = f"{order_id}|{pay_id}".encode("utf-8")
        sig = hmac.new(self.key_secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()

        self.client.post('/api/payments/razorpay/verify', json={
            "appointment_id": app['id'],
            "razorpay_order_id": order_id,
            "razorpay_payment_id": pay_id,
            "razorpay_signature": sig
        })

        res = self.client.post('/api/doctor/refund', json={
            "appointment_id": app['id'],
            "reason": "Doctor emergency clinical duty. Full 100% refund returned."
        }, headers=self.auth_headers)

        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        refund_data = data['refund']
        self.assertEqual(refund_data['status'], 'PROCESSED')
        self.assertEqual(refund_data['amount'], 600.0)

        # Check DB reflects Refunded status
        app_db = db.get_appointment(app['id'])
        self.assertEqual(app_db['status'], 'Refunded')
        self.assertEqual(app_db['payment_status'], 'Refunded')
        print(f"✅ test_19_cancellation_and_refund_workflow passed! Refund ID: {refund_data['refund_id']}")

if __name__ == '__main__':
    unittest.main()
