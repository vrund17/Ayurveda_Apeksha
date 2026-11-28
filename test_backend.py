"""
Comprehensive automated tests for Dr. Apkesha Patel Ayurveda Backend & Payment Gateway.
Tests appointment booking, every payment method, contact enquiries, clinical assessments,
admin statistics, and digital invoice generation.
"""

import unittest
import json
from server import app
import database as db

class AyurvedaBackendTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = app.test_client()
        db.init_db()
        cls.doctor_token = db.create_doctor_session("admin")
        cls.auth_headers = {"Authorization": f"Bearer {cls.doctor_token}"}

    def test_01_doctor_info(self):
        res = self.client.get('/api/doctor-info')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertIn('doctor', data)
        self.assertEqual(data['doctor']['doctor_name'], 'Dr. Apkesha Patel')
        self.assertEqual(float(data['doctor']['online_fee']), 600.0)
        self.assertEqual(float(data['doctor']['in_clinic_fee']), 500.0)
        print("✅ test_01_doctor_info passed!")

    def test_02_create_online_appointment(self):
        payload = {
            "patient_name": "Test Online Patient",
            "phone": "+91 98980 12345",
            "email": "test.online@gmail.com",
            "language": "Gujarati",
            "consultation_mode": "Online Video Call",
            "appointment_date": "2026-11-28",
            "time_slot": "02:00 PM – 02:30 PM",
            "health_concern": "digestive",
            "notes": "Testing online appointment booking flow"
        }
        res = self.client.post('/api/appointments', json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertTrue(data['success'])
        app_data = data['appointment']
        self.assertTrue(app_data['id'].startswith('AP-'))
        self.assertEqual(app_data['fee'], 600.0)
        self.assertEqual(app_data['status'], 'AWAITING_DOCTOR_APPROVAL')
        self.assertEqual(app_data['payment_status'], 'PENDING')
        self.assertIn('doctor_whatsapp_url', data)
        self.assertIn('8347675394', data['doctor_whatsapp_url'])
        AyurvedaBackendTests.online_app_id = app_data['id']
        print(f"✅ test_02_create_online_appointment passed! ID: {app_data['id']}")

    def test_03_create_offline_appointment(self):
        payload = {
            "patient_name": "Test Clinic Patient",
            "phone": "+91 97234 56789",
            "email": "test.clinic@gmail.com",
            "language": "Hindi",
            "consultation_mode": "In-Person (Lunawada)",
            "appointment_date": "2026-11-29",
            "time_slot": "05:00 PM – 05:30 PM",
            "health_concern": "joint",
            "notes": "Testing clinic pulse examination booking"
        }
        res = self.client.post('/api/appointments', json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertTrue(data['success'])
        app_data = data['appointment']
        self.assertEqual(app_data['fee'], 500.0)
        AyurvedaBackendTests.offline_app_id = app_data['id']
        print(f"✅ test_03_create_offline_appointment passed! ID: {app_data['id']}")

    def test_04_payment_initiate(self):
        res = self.client.post('/api/payments/initiate', json={"appointment_id": self.online_app_id})
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertIn('upi', data)
        self.assertTrue(data['upi']['uri'].startswith('upi://pay?'))
        self.assertEqual(data['amount'], 600.0)
        self.assertIn('banks', data)
        self.assertIn('wallets', data)
        print("✅ test_04_payment_initiate passed!")

    def test_05_payment_verify_upi(self):
        payload = {
            "appointment_id": self.online_app_id,
            "payment_method": "upi_qr",
            "amount": 600.0,
            "transaction_ref": "UPI992018274102",
            "payer_details": {"vpa": "patient@oksbi"}
        }
        res = self.client.post('/api/payments/verify', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['payment']['status'], 'SUCCESS')
        self.assertEqual(data['payment']['payment_method'], 'upi_qr')
        self.assertEqual(data['appointment']['payment_status'], 'PAID')
        self.assertEqual(data['appointment']['status'], 'CONFIRMED')
        print("✅ test_05_payment_verify_upi passed!")

    def test_06_payment_verify_card(self):
        # Create dedicated appointment for Card test
        res_app = self.client.post('/api/appointments', json={
            "patient_name": "Card Test User",
            "phone": "+91 98250 99999",
            "appointment_date": "2026-11-30",
            "time_slot": "08:30 PM – 09:00 PM",
            "consultation_mode": "Online Video Call"
        })
        card_app_id = res_app.get_json()['appointment']['id']

        payload = {
            "appointment_id": card_app_id,
            "payment_method": "card",
            "amount": 600.0,
            "card_number": "4111 2222 3333 4444",
            "card_holder": "CARD TEST USER",
            "expiry": "12/28"
        }
        res = self.client.post('/api/payments/verify', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['payment']['payment_method'], 'card')
        self.assertEqual(data['appointment']['payment_status'], 'PAID')
        print("✅ test_06_payment_verify_card passed!")

    def test_07_payment_verify_netbanking(self):
        res_app = self.client.post('/api/appointments', json={
            "patient_name": "NetBanking User",
            "phone": "+91 98250 88888",
            "appointment_date": "2026-11-30",
            "time_slot": "03:00 PM – 03:30 PM",
            "consultation_mode": "Online Video Call"
        })
        nb_app_id = res_app.get_json()['appointment']['id']

        payload = {
            "appointment_id": nb_app_id,
            "payment_method": "netbanking",
            "amount": 600.0,
            "bank_code": "HDFC"
        }
        res = self.client.post('/api/payments/verify', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['payment']['payment_method'], 'netbanking')
        self.assertEqual(data['appointment']['payment_status'], 'PAID')
        print("✅ test_07_payment_verify_netbanking passed!")

    def test_08_payment_verify_wallet(self):
        res_app = self.client.post('/api/appointments', json={
            "patient_name": "Wallet User",
            "phone": "+91 98250 77777",
            "appointment_date": "2026-11-30",
            "time_slot": "04:00 PM – 04:30 PM",
            "consultation_mode": "Online Video Call"
        })
        w_app_id = res_app.get_json()['appointment']['id']

        payload = {
            "appointment_id": w_app_id,
            "payment_method": "wallet",
            "amount": 600.0,
            "wallet": "Paytm"
        }
        res = self.client.post('/api/payments/verify', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['payment']['payment_method'], 'wallet')
        self.assertEqual(data['appointment']['payment_status'], 'PAID')
        print("✅ test_08_payment_verify_wallet passed!")

    def test_09_payment_pay_at_clinic(self):
        payload = {
            "appointment_id": self.offline_app_id,
            "payment_method": "cash_at_clinic",
            "amount": 500.0
        }
        res = self.client.post('/api/payments/verify', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['payment']['payment_method'], 'cash_at_clinic')
        self.assertEqual(data['appointment']['payment_status'], 'PAY_AT_CLINIC')
        self.assertEqual(data['appointment']['status'], 'AWAITING_DOCTOR_APPROVAL')
        print("✅ test_09_payment_pay_at_clinic passed!")

    def test_10_invoice_html(self):
        res = self.client.get(f'/api/payments/{self.online_app_id}/invoice')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Dr. Apkesha Patel', res.data)
        self.assertIn(b'Invoice / Receipt No.', res.data)
        self.assertIn(b'600.00', res.data)
        print("✅ test_10_invoice_html passed!")

    def test_11_contact_api(self):
        payload = {
            "name": "Anil Suthar",
            "phone": "+91 94280 12345",
            "email": "anil.suthar@gmail.com",
            "subject": "Ayurvedic Treatment for Chronic Sinusitis",
            "message": "Namaste Doctor, how many days does chronic sinusitis treatment take?"
        }
        res = self.client.post('/api/contact', json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertTrue(data['success'])

        # Query contacts (authenticated doctor)
        res_list = self.client.get('/api/contact', headers=self.auth_headers)
        self.assertEqual(res_list.status_code, 200)
        self.assertGreaterEqual(res_list.get_json()['count'], 1)
        print("✅ test_11_contact_api passed!")

    def test_12_assessments_api(self):
        payload = {
            "type": "prakriti",
            "phone": "+91 98980 12345",
            "name": "Test Online Patient",
            "results": {
                "dominant": "pitta",
                "answers": {"vata": 1, "pitta": 3, "kapha": 0}
            }
        }
        res = self.client.post('/api/assessments', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertIn('assessment_id', data)
        print("✅ test_12_assessments_api passed!")

    def test_13_admin_stats(self):
        res = self.client.get('/api/admin/stats', headers=self.auth_headers)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        s = data['stats']
        self.assertGreaterEqual(s['total_appointments'], 5)
        self.assertGreater(s['total_revenue'], 0)
        print(f"✅ test_13_admin_stats passed! Stats: {s}")

    def test_14_admin_page(self):
        res = self.client.get('/admin')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Dr. Apkesha Patel', res.data)
        self.assertIn(b'Clinic Practice Management', res.data)
        print("✅ test_14_admin_page passed!")

    def test_15_doctor_decision_confirm(self):
        res = self.client.get(f'/api/doctor/decision?id={self.online_app_id}&action=confirm')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['action'], 'confirmed')
        self.assertEqual(data['appointment']['status'], 'CONFIRMED')
        self.assertIn('whatsapp_msg', data)
        self.assertIn('CONFIRMED', data['whatsapp_msg'])
        print("✅ test_15_doctor_decision_confirm passed!")

    def test_16_doctor_decision_cancel_and_refund(self):
        # Create appointment and pay
        res_app = self.client.post('/api/appointments', json={
            "patient_name": "Refund Patient",
            "phone": "+91 98765 43210",
            "appointment_date": "2026-11-29",
            "time_slot": "03:00 PM \u2013 03:30 PM",
            "consultation_mode": "Online Video Call"
        })
        refund_app_id = res_app.get_json()['appointment']['id']
        self.client.post('/api/payments/verify', json={
            "appointment_id": refund_app_id,
            "payment_method": "card",
            "amount": 600.0
        })

        # Doctor declines because of unavailability -> 100% full refund
        res = self.client.get(f'/api/doctor/decision?id={refund_app_id}&action=cancel&reason=Doctor+unavailable+at+slot')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertEqual(data['action'], 'cancelled_refunded')
        self.assertEqual(data['appointment']['status'], 'CANCELLED_REFUNDED')
        self.assertEqual(data['appointment']['payment_status'], 'REFUNDED')
        self.assertEqual(data['refund']['amount'], 600.0)
        self.assertEqual(data['refund']['status'], 'PROCESSED')
        self.assertIn('whatsapp_msg', data)
        self.assertIn('100% Refund', data['whatsapp_msg'])
        print("✅ test_16_doctor_decision_cancel_and_refund passed!")

    def test_17_razorpay_order_create(self):
        payload = {"appointment_id": self.online_app_id, "amount": 600.0}
        res = self.client.post('/api/payments/razorpay/create-order', json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertIn('order_id', data)
        self.assertEqual(data['amount'], 60000)
        self.assertEqual(data['currency'], 'INR')
        self.assertIn('key', data)
        print("✅ test_17_razorpay_order_create passed!")

    def test_18_invoice_resilience_and_fallback(self):
        # Test invoice with spaced ID like "AP - 982833" and query param fallback
        res = self.client.get('/api/payments/AP%20-%20982833/invoice?patient_name=vrund&fee=600&mode=Online')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Dr. Apkesha Patel', res.data)
        self.assertIn(b'vrund', res.data)
        self.assertIn(b'600.00', res.data)
        print("✅ test_18_invoice_resilience_and_fallback passed!")

    def test_19_settings_razorpay_update(self):
        res = self.client.post('/api/doctor-info', json={
            "razorpay_key_id": "rzp_test_sample123",
            "razorpay_key_secret": "test_secret_abc"
        }, headers=self.auth_headers)
        self.assertEqual(res.status_code, 200)
        res_info = self.client.get('/api/doctor-info')
        data = res_info.get_json()
        self.assertEqual(data['doctor']['razorpay_key_id'], 'rzp_test_sample123')
        print("✅ test_19_settings_razorpay_update passed!")

    def test_20_slots_and_auth(self):
        # 1. Test Doctor Login Authentication
        login_res = self.client.post('/api/auth/login', json={"username": "admin", "password": "admin"})
        self.assertEqual(login_res.status_code, 200)
        auth_data = login_res.get_json()
        self.assertTrue(auth_data['success'])
        self.assertEqual(auth_data['user']['username'], 'admin')
        login_token = auth_data['token']
        doc_headers = {"Authorization": f"Bearer {login_token}"}

        # Invalid credentials test
        invalid_login = self.client.post('/api/auth/login', json={"username": "wrong", "password": "bad"})
        self.assertEqual(invalid_login.status_code, 401)

        # 2. Test 7-Day Slot Schedule
        week_res = self.client.get('/api/slots/week')
        self.assertEqual(week_res.status_code, 200)
        week_data = week_res.get_json()
        self.assertTrue(week_data['success'])
        self.assertEqual(len(week_data['week']), 7)

        # 3. Test Toggle Slot Availability with Doctor Token
        today_str = week_data['week'][0]['date']
        toggle_res = self.client.post('/api/slots/toggle', json={
            "date": today_str,
            "mode": "online",
            "time_slot": "02:00 PM – 02:30 PM",
            "is_available": False
        }, headers=doc_headers)
        self.assertEqual(toggle_res.status_code, 200)

        # 4. Test Single Date Slots
        slots_res = self.client.get(f'/api/slots?date={today_str}&mode=online')
        self.assertEqual(slots_res.status_code, 200)
        s_data = slots_res.get_json()
        self.assertTrue(s_data['success'])
        target_slot = next((s for s in s_data['slots'] if s['time_slot'] == "02:00 PM – 02:30 PM"), None)
        self.assertIsNotNone(target_slot)
        self.assertFalse(target_slot['is_available'])
        print("✅ test_20_slots_and_auth passed!")

    def test_21_security_unauthenticated_appointments_leak_blocked(self):
        """Verifies that unauthorized requests cannot harvest patient consultation records (Zero Data Leak)."""
        res = self.client.get('/api/appointments')
        self.assertEqual(res.status_code, 401)
        data = res.get_json()
        self.assertFalse(data['success'])
        self.assertIn('Unauthorized', data['error'])

        # Authorized doctor can read appointments list
        res_auth = self.client.get('/api/appointments', headers=self.auth_headers)
        self.assertEqual(res_auth.status_code, 200)
        self.assertTrue(res_auth.get_json()['success'])
        print("✅ test_21_security_unauthenticated_appointments_leak_blocked passed!")

    def test_22_security_patient_phone_verification(self):
        """Verifies that a patient can ONLY check their own appointment with matching verified mobile number."""
        # 1. Matching phone & ID -> returns appointment successfully
        res_ok = self.client.get(f'/api/appointments/{self.online_app_id}?phone=9898012345')
        self.assertEqual(res_ok.status_code, 200)
        self.assertTrue(res_ok.get_json()['success'])

        # 2. Wrong phone -> blocked with 403 Forbidden
        res_wrong = self.client.get(f'/api/appointments/{self.online_app_id}?phone=9999900000')
        self.assertEqual(res_wrong.status_code, 403)

        # 3. No phone and no doctor auth -> blocked with 401
        res_no_auth = self.client.get(f'/api/appointments/{self.online_app_id}')
        self.assertEqual(res_no_auth.status_code, 401)
        print("✅ test_22_security_patient_phone_verification passed!")

    def test_23_security_contact_inquiries_leak_blocked(self):
        """Verifies that confidential patient inquiries cannot be scraped without doctor session."""
        res = self.client.get('/api/contact')
        self.assertEqual(res.status_code, 401)
        self.assertFalse(res.get_json()['success'])

        # Doctor with token can view inquiries
        res_auth = self.client.get('/api/contact', headers=self.auth_headers)
        self.assertEqual(res_auth.status_code, 200)
        self.assertTrue(res_auth.get_json()['success'])
        print("✅ test_23_security_contact_inquiries_leak_blocked passed!")

    def test_24_security_directory_traversal_and_database_exposure_blocked(self):
        """Verifies that sensitive database files, python sources, and secrets are strictly blocked."""
        # Block direct SQLite download
        res_db = self.client.get('/ayurveda.db')
        self.assertEqual(res_db.status_code, 403)

        # Block Python source files
        res_py = self.client.get('/server.py')
        self.assertEqual(res_py.status_code, 403)

        # Block dotfiles (.git, .env)
        res_dot = self.client.get('/.env')
        self.assertEqual(res_dot.status_code, 403)

        # Block path traversal
        res_trav = self.client.get('/..%2f..%2fetc%2fpasswd')
        self.assertIn(res_trav.status_code, [400, 403, 404])
        print("✅ test_24_security_directory_traversal_and_database_exposure_blocked passed!")

    def test_25_security_headers_present(self):
        """Verifies comprehensive defense-in-depth security headers (CSP, HSTS, X-Frame-Options, etc.)."""
        res = self.client.get('/')
        self.assertEqual(res.headers.get('X-Frame-Options'), 'SAMEORIGIN')
        self.assertEqual(res.headers.get('X-Content-Type-Options'), 'nosniff')
        self.assertIn('max-age=31536000', res.headers.get('Strict-Transport-Security', ''))
        self.assertIn('default-src', res.headers.get('Content-Security-Policy', ''))
        print("✅ test_25_security_headers_present passed!")

    def test_26_security_brute_force_lockout(self):
        """Verifies that 5 consecutive failed logins trigger 429 Too Many Requests lockout."""
        from server import security_limiter
        test_ip = "192.168.1.99"
        # Reset any prior state for test IP
        security_limiter.reset_login(test_ip)

        for _ in range(5):
            res = self.client.post('/api/auth/login', json={"username": "admin", "password": "wrongpassword"}, environ_base={'REMOTE_ADDR': test_ip})
            self.assertEqual(res.status_code, 401)

        # 6th attempt must be blocked by rate limiter with 429
        res_locked = self.client.post('/api/auth/login', json={"username": "admin", "password": "wrongpassword"}, environ_base={'REMOTE_ADDR': test_ip})
        self.assertEqual(res_locked.status_code, 429)
        self.assertIn('Too many failed login attempts', res_locked.get_json()['error'])
        # Cleanup
        security_limiter.reset_login(test_ip)
        print("✅ test_26_security_brute_force_lockout passed!")

if __name__ == '__main__':
    unittest.main()
