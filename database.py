"""
Database management module for Dr. Apkesha Patel Ayurvedic Healthcare Website.
Uses SQLite for zero-setup, reliable and fast embedded persistence.
"""

import sqlite3
import os
import json
import time
import secrets
from datetime import datetime, date
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayurveda.db")

def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    # Appointments table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id TEXT PRIMARY KEY,
        patient_name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT,
        language TEXT DEFAULT 'English',
        consultation_mode TEXT NOT NULL,
        appointment_date TEXT NOT NULL,
        time_slot TEXT NOT NULL,
        health_concern TEXT,
        notes TEXT,
        fee REAL NOT NULL,
        status TEXT DEFAULT 'PENDING',
        payment_status TEXT DEFAULT 'PENDING',
        payment_method TEXT,
        transaction_id TEXT,
        assessment_data TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        updated_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Payments table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS payments (
        id TEXT PRIMARY KEY,
        appointment_id TEXT NOT NULL,
        amount REAL NOT NULL,
        currency TEXT DEFAULT 'INR',
        payment_method TEXT NOT NULL,
        provider TEXT DEFAULT 'Direct Gateway',
        status TEXT NOT NULL,
        transaction_ref TEXT,
        payer_details TEXT,
        receipt_number TEXT UNIQUE,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE
    )
    """)

    # Refunds table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS refunds (
        id TEXT PRIMARY KEY,
        appointment_id TEXT NOT NULL,
        payment_id TEXT,
        amount REAL NOT NULL,
        reason TEXT,
        status TEXT DEFAULT 'PROCESSED',
        transaction_ref TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE
    )
    """)

    # Add refund and Razorpay columns to appointments if they don't exist
    cursor.execute("PRAGMA table_info(appointments)")
    cols = [r["name"] for r in cursor.fetchall()]
    if "order_id" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN order_id TEXT")
    if "razorpay_payment_id" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN razorpay_payment_id TEXT")
    if "razorpay_signature" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN razorpay_signature TEXT")
    if "reason_for_consultation" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN reason_for_consultation TEXT")
    if "refund_id" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN refund_id TEXT")
    if "refund_amount" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN refund_amount REAL")
    if "refund_status" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN refund_status TEXT")
    if "refund_reason" not in cols:
        cursor.execute("ALTER TABLE appointments ADD COLUMN refund_reason TEXT")

    # Add Razorpay tracking columns to payments if they don't exist
    cursor.execute("PRAGMA table_info(payments)")
    p_cols = [r["name"] for r in cursor.fetchall()]
    if "order_id" not in p_cols:
        cursor.execute("ALTER TABLE payments ADD COLUMN order_id TEXT")
    if "payment_id" not in p_cols:
        cursor.execute("ALTER TABLE payments ADD COLUMN payment_id TEXT")
    if "signature" not in p_cols:
        cursor.execute("ALTER TABLE payments ADD COLUMN signature TEXT")
    if "error_code" not in p_cols:
        cursor.execute("ALTER TABLE payments ADD COLUMN error_code TEXT")
    if "error_description" not in p_cols:
        cursor.execute("ALTER TABLE payments ADD COLUMN error_description TEXT")
    if "verified_at" not in p_cols:
        cursor.execute("ALTER TABLE payments ADD COLUMN verified_at REAL")

    # Doctor 7-day schedule slots table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctor_slots (
        id TEXT PRIMARY KEY,
        slot_date TEXT NOT NULL,
        mode TEXT NOT NULL,
        time_slot TEXT NOT NULL,
        is_available INTEGER DEFAULT 1,
        booked_appointment_id TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(slot_date, mode, time_slot)
    )
    """)

    # Temporary slot reservation table for concurrency & double booking prevention
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS slot_reservations (
        id TEXT PRIMARY KEY,
        slot_date TEXT NOT NULL,
        mode TEXT NOT NULL,
        time_slot TEXT NOT NULL,
        appointment_id TEXT NOT NULL,
        session_token TEXT,
        expires_at REAL NOT NULL,
        created_at REAL NOT NULL,
        UNIQUE(slot_date, mode, time_slot)
    )
    """)

    # Webhook events table for idempotent event processing
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS webhook_events (
        id TEXT PRIMARY KEY,
        event_id TEXT UNIQUE,
        event_type TEXT NOT NULL,
        payload TEXT NOT NULL,
        status TEXT DEFAULT 'PROCESSED',
        processed_at REAL NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Transactional email notification logs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS email_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        appointment_id TEXT NOT NULL,
        recipient TEXT NOT NULL,
        email_type TEXT NOT NULL,
        subject TEXT NOT NULL,
        status TEXT NOT NULL,
        error_message TEXT,
        sent_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Secure Doctor Users table with cryptographic password hashing
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctor_users (
        username TEXT PRIMARY KEY,
        password_hash TEXT NOT NULL,
        name TEXT NOT NULL,
        role TEXT DEFAULT 'doctor',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        updated_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Seed default doctor account securely if not exists
    # IMPORTANT: Username and password are ALWAYS read from environment variables.
    # No hardcoded defaults. If env vars are missing, no account is seeded.
    default_admin_user = os.environ.get("DOCTOR_ADMIN_USERNAME", "").strip()
    default_admin_pwd = os.environ.get("DOCTOR_ADMIN_PASSWORD", "").strip()
    if default_admin_user and default_admin_pwd:
        cursor.execute("SELECT COUNT(*) FROM doctor_users WHERE username = ?", (default_admin_user,))
        if cursor.fetchone()[0] == 0:
            admin_hash = generate_password_hash(default_admin_pwd, method="scrypt")
            cursor.execute("""
                INSERT INTO doctor_users (username, password_hash, name, role)
                VALUES (?, ?, 'Dr. Apkesha Patel', 'doctor')
            """, (default_admin_user, admin_hash))

    # Contact inquiries table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT,
        subject TEXT,
        message TEXT NOT NULL,
        status TEXT DEFAULT 'NEW',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Clinical assessments table (Prakriti, Triage)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assessments (
        id TEXT PRIMARY KEY,
        patient_phone TEXT,
        patient_name TEXT,
        assessment_type TEXT NOT NULL,
        results_json TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Doctor and clinic settings
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
    )
    """)

    # Doctor authenticated sessions table (anti-tamper & auto-expiring)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctor_sessions (
        token TEXT PRIMARY KEY,
        username TEXT NOT NULL,
        created_at REAL NOT NULL,
        expires_at REAL NOT NULL
    )
    """)

    # Seed initial settings if not present
    default_settings = {
        "doctor_name": "Dr. Apkesha Patel",
        "degree": "BAMS – Bachelor of Ayurvedic Medicine and Surgery",
        "title": "Ayurvedic Physician | AYUSH Medical Officer (Govt. Primary Health Centre, Gujarat)",
        "experience": "4+ Years of Professional Healthcare Experience",
        "phone": "+91 83476 75394",
        "whatsapp": "918347675394",
        "email": "apexapatel316@gmail.com",
        "online_fee": "600",
        "in_clinic_fee": "500",
        "clinic_address": "Lunawada, Mahisagar, Gujarat 389230",
        "upi_id": "apexapatel316@okaxis",
        "upi_payee_name": "Dr Apkesha Patel Ayurveda",
        "merchant_code": "AYUR-LUNAWADA-01"
    }

    for k, v in default_settings.items():
        cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", (k, v))

    # Seed a few realistic appointments for showcase if table is completely empty
    cursor.execute("SELECT COUNT(*) FROM appointments")
    if cursor.fetchone()[0] == 0:
        seed_sample_data(cursor)

    conn.commit()
    conn.close()

def seed_sample_data(cursor):
    samples = [
        ("AP-784012", "Rameshchandra Joshi", "+91 98251 44521", "ramesh.j@gmail.com", "Gujarati", "In-Person (Lunawada)", "2026-11-25", "05:00 PM – 05:30 PM", "joint", "Chronic knee stiffness and joint pain during winter", 500.0, "CONFIRMED", "PAID", "upi_qr", "UPI-904820194821", None, "2026-11-20 10:15:00"),
        ("AP-784013", "Priyanka Sharma", "+91 94290 88712", "priyanka.s@outlook.com", "Hindi", "Online Video Call", "2026-11-24", "02:00 PM – 02:30 PM", "digestive", "Severe acidity, heartburn, and irregular digestion for 6 months", 600.0, "CONFIRMED", "PAID", "card", "TXN-CRD-88294104", None, "2026-11-21 14:30:00"),
        ("AP-784014", "Mehulbhai Patel", "+91 97123 65489", "mehul.patel@gmail.com", "Gujarati", "In-Person (Lunawada)", "2026-11-26", "06:00 PM – 06:30 PM", "lifestyle", "General vitality checkup and seasonal Panchakarma consultation", 500.0, "CONFIRMED", "PAY_AT_CLINIC", "cash_at_clinic", None, None, "2026-11-22 09:20:00"),
        ("AP-784015", "Ananya Rao", "+91 98840 12390", "ananya.rao@gmail.com", "English", "Online Video Call", "2026-11-25", "08:30 PM – 09:00 PM", "stress", "Insomnia, stress management and chronic anxiety", 600.0, "CONFIRMED", "PAID", "netbanking", "NB-HDFC-993021", None, "2026-11-22 16:45:00"),
        ("AP-784016", "Jayshreeben Barot", "+91 99042 33145", "", "Gujarati", "In-Person (Lunawada)", "2026-11-27", "05:30 PM – 06:00 PM", "womens", "Hormonal balance and menstrual regularity consultation", 500.0, "PENDING", "PENDING", None, None, None, "2026-11-23 11:10:00")
    ]

    for s in samples:
        cursor.execute("""
            INSERT INTO appointments (
                id, patient_name, phone, email, language, consultation_mode,
                appointment_date, time_slot, health_concern, notes, fee,
                status, payment_status, payment_method, transaction_id, assessment_data, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, s)

        if s[12] == "PAID":
            receipt_num = f"RCP-{s[0].replace('AP-', '')}"
            cursor.execute("""
                INSERT INTO payments (
                    id, appointment_id, amount, currency, payment_method, provider,
                    status, transaction_ref, payer_details, receipt_number, created_at
                ) VALUES (?, ?, ?, 'INR', ?, 'Direct Gateway', 'SUCCESS', ?, ?, ?, ?)
            """, (f"PAY-{s[0].replace('AP-', '')}", s[0], s[10], s[13], s[14], json.dumps({"verified": True}), receipt_num, s[16]))

    # Add sample contact enquiries
    cursor.execute("""
        INSERT INTO contacts (name, phone, email, subject, message, created_at)
        VALUES 
        ('Dr. K. V. Shah', '+91 98240 11223', 'kvshah@gmail.com', 'Ayurvedic CME Seminar Inquiry', 'Greetings Dr. Apkesha. We would like to invite you as guest speaker for clinical Panchakarma session.', '2026-11-21 15:20:00'),
        ('Bhavik Mehta', '+91 97234 55667', 'bhavik@gmail.com', 'Medicines Courier Service', 'Namaste Doctor, do you provide home delivery of prepared herbal decoctions outside Gujarat?', '2026-11-22 11:05:00')
    """)

# ============================================================
# DOCTOR AUTHENTICATION & PATIENT DATA SECURITY
# ============================================================
def create_doctor_session(username="admin", duration_seconds=86400):
    """Generates a secure 256-bit cryptographically random doctor session token."""
    token = f"DOC-SEC-{secrets.token_urlsafe(32)}"
    now = time.time()
    expires = now + duration_seconds
    conn = get_db()
    cursor = conn.cursor()
    # Clean up expired sessions
    cursor.execute("DELETE FROM doctor_sessions WHERE expires_at < ?", (now,))
    cursor.execute("""
        INSERT INTO doctor_sessions (token, username, created_at, expires_at)
        VALUES (?, ?, ?, ?)
    """, (token, username, now, expires))
    conn.commit()
    conn.close()
    return token

def verify_doctor_session(token):
    """Verifies that the provided token corresponds to an active, unexpired doctor session."""
    if not token:
        return False
    if str(token).startswith("Bearer "):
        token = str(token)[7:].strip()
    token = str(token).strip()
    if not token:
        return False
    now = time.time()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT expires_at FROM doctor_sessions WHERE token = ?", (token,))
    row = cursor.fetchone()
    conn.close()
    if row and row["expires_at"] > now:
        return True
    return False

def revoke_doctor_session(token):
    """Revokes a doctor session on logout."""
    if not token:
        return
    if str(token).startswith("Bearer "):
        token = str(token)[7:].strip()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM doctor_sessions WHERE token = ?", (token.strip(),))
    conn.commit()
    conn.close()

def verify_doctor_password(username, password):
    """
    Verifies doctor credentials using secure cryptographic password hashing.
    NEVER falls back to environment variables or plaintext comparison.
    """
    if not username or not password:
        return False
    clean_user = str(username).strip()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM doctor_users WHERE username = ?", (clean_user,))
    row = cursor.fetchone()
    conn.close()
    if row and row["password_hash"]:
        try:
            return check_password_hash(row["password_hash"], password)
        except Exception:
            return False
    return False

def set_doctor_password(username, new_password):
    """Updates doctor password with salted cryptographic hash (scrypt)."""
    if not username or not new_password:
        return False
    if len(new_password) < 8:
        return False
    pwd_hash = generate_password_hash(new_password, method="scrypt")
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO doctor_users (username, password_hash, name, role, updated_at)
        VALUES (?, ?, 'Dr. Apkesha Patel', 'doctor', CURRENT_TIMESTAMP)
        ON CONFLICT(username) DO UPDATE SET password_hash = excluded.password_hash, updated_at = CURRENT_TIMESTAMP
    """, (str(username).strip(), pwd_hash))
    conn.commit()
    conn.close()
    return True

def get_patient_appointment(app_id, phone):
    """
    Safely retrieves a single appointment for a patient ONLY when their registered mobile number matches.
    Prevents unauthorized access / patient enumeration / data scraping.
    """
    if not app_id or not phone:
        return None
    clean_id = str(app_id).strip()
    clean_req_phone = "".join([c for c in str(phone) if c.isdigit()])
    if len(clean_req_phone) < 10:
        return None
    req_last10 = clean_req_phone[-10:]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments WHERE id = ?", (clean_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    app_dict = dict(row)
    app_phone = "".join([c for c in str(app_dict.get("phone", "")) if c.isdigit()])
    if len(app_phone) < 10 or app_phone[-10:] != req_last10:
        return None

    return app_dict

# CRUD Helpers
def get_settings():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT key, value FROM settings")
    rows = cursor.fetchall()
    conn.close()
    return {row["key"]: row["value"] for row in rows}

def update_settings(updates):
    conn = get_db()
    cursor = conn.cursor()
    for k, v in updates.items():
        cursor.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (k, str(v)))
    conn.commit()
    conn.close()

def create_appointment(data):
    conn = get_db()
    cursor = conn.cursor()

    app_id = data.get("id")
    if not app_id:
        import time
        app_id = f"AP-{int(time.time() * 1000) % 1000000:06d}"

    fee = float(data.get("fee", 600.0 if "online" in str(data.get("consultation_mode", "")).lower() else 500.0))
    status = data.get("status", "Pending Payment")
    payment_status = data.get("payment_status", "Created")
    reason = (data.get("reason_for_consultation") or data.get("notes") or "").strip()

    cursor.execute("""
        INSERT INTO appointments (
            id, patient_name, phone, email, language, consultation_mode,
            appointment_date, time_slot, health_concern, notes, fee,
            status, payment_status, payment_method, transaction_id, assessment_data,
            reason_for_consultation, order_id
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        app_id,
        data.get("patient_name", "").strip(),
        data.get("phone", "").strip(),
        data.get("email", "").strip(),
        data.get("language", "English"),
        data.get("consultation_mode", "Online Video Call"),
        data.get("appointment_date"),
        data.get("time_slot"),
        data.get("health_concern", "general"),
        reason,
        fee,
        status,
        payment_status,
        data.get("payment_method"),
        data.get("transaction_id"),
        json.dumps(data.get("assessment_data")) if data.get("assessment_data") else None,
        reason,
        data.get("order_id")
    ))

    conn.commit()
    conn.close()
    return get_appointment(app_id)

def get_appointment(app_id):
    if not app_id:
        return None
    clean_id = str(app_id).replace(" ", "").strip()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments WHERE id = ? OR id = ?", (clean_id, str(app_id).strip()))
    row = cursor.fetchone()
    if not row:
        cursor.execute("SELECT * FROM appointments WHERE id LIKE ? ORDER BY created_at DESC LIMIT 1", (f"%{clean_id}%",))
        row = cursor.fetchone()
    conn.close()
    if row:
        app_dict = dict(row)
        if not app_dict.get("reason_for_consultation"):
            app_dict["reason_for_consultation"] = app_dict.get("notes", "")
        return app_dict
    return None

def process_refund(appointment_id, reason="Doctor unavailable at requested time slot. 100% refund initiated."):
    conn = get_db()
    cursor = conn.cursor()

    app = get_appointment(appointment_id)
    if not app:
        conn.close()
        return None

    import uuid
    refund_id = f"REF-{uuid.uuid4().hex[:8].upper()}"
    amount = float(app["fee"])

    # Find latest payment for this appointment
    cursor.execute("SELECT id, transaction_ref, payment_id FROM payments WHERE appointment_id = ? AND status = 'SUCCESS' ORDER BY created_at DESC LIMIT 1", (app["id"],))
    pay_row = cursor.fetchone()
    pay_id = pay_row["id"] if pay_row else None
    txn_ref = (pay_row["payment_id"] if pay_row and pay_row["payment_id"] else None) or (pay_row["transaction_ref"] if pay_row else f"REF-TXN-{refund_id}")

    cursor.execute("""
        INSERT INTO refunds (id, appointment_id, payment_id, amount, reason, status, transaction_ref)
        VALUES (?, ?, ?, ?, ?, 'PROCESSED', ?)
    """, (refund_id, app["id"], pay_id, amount, reason, txn_ref))

    cursor.execute("""
        UPDATE appointments 
        SET status = 'Refunded', payment_status = 'Refunded',
            refund_id = ?, refund_amount = ?, refund_status = 'PROCESSED', refund_reason = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (refund_id, amount, reason, app["id"]))

    conn.commit()
    conn.close()

    # Free the slot in doctor schedule
    free_slot(app["id"])

    updated_app = get_appointment(app["id"])
    return {
        "refund_id": refund_id,
        "amount": amount,
        "status": "PROCESSED",
        "reason": reason,
        "appointment": updated_app
    }

def doctor_decision(appointment_id, action, reason=""):
    app = get_appointment(appointment_id)
    if not app:
        return {"success": False, "error": "Appointment not found"}

    action_norm = action.lower().strip()
    if action_norm in ("confirm", "approve", "yes"):
        updated = update_appointment(app["id"], {"status": "Confirmed"})
        return {
            "success": True,
            "action": "confirmed",
            "status": "Confirmed",
            "appointment": updated,
            "message": f"Appointment {app['id']} confirmed successfully! Patient slot is secured."
        }
    elif action_norm in ("cancel", "decline", "no", "refund"):
        refund_res = process_refund(app["id"], reason=reason or "Doctor unavailable at requested time slot. 100% full refund initiated.")
        return {
            "success": True,
            "action": "refunded",
            "status": "Refunded",
            "refund": refund_res,
            "appointment": refund_res["appointment"] if refund_res else get_appointment(app["id"]),
            "message": f"Appointment {app['id']} has been cancelled and full refund of ₹{app['fee']} has been processed."
        }
    else:
        return {"success": False, "error": f"Unknown action: {action}"}

def get_appointments(phone=None, date_filter=None, status=None, limit=200):
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM appointments WHERE 1=1"
    params = []

    if phone:
        clean_p = "".join([c for c in phone if c.isdigit()])
        if len(clean_p) >= 10:
            clean_p = clean_p[-10:]
            query += " AND phone LIKE ?"
            params.append(f"%{clean_p}%")
        else:
            query += " AND phone LIKE ?"
            params.append(f"%{phone}%")

    if date_filter:
        query += " AND appointment_date = ?"
        params.append(date_filter)

    if status and str(status).upper() not in ("ALL", "ALL APPOINTMENTS", ""):
        s_norm = str(status).upper().strip()
        if s_norm in ("PENDING", "PENDING_PAYMENT", "PENDING PAYMENT"):
            query += " AND (status IN ('Pending Payment', 'PENDING', 'PENDING_PAYMENT', 'AWAITING_DOCTOR_APPROVAL') OR payment_status IN ('Created', 'PENDING', 'Pending'))"
        elif s_norm in ("CONFIRMED",):
            query += " AND status = 'Confirmed'"
        elif s_norm in ("COMPLETED",):
            query += " AND status = 'Completed'"
        elif s_norm in ("CANCELLED",):
            query += " AND (status LIKE 'Cancel%' OR payment_status = 'CANCELLED')"
        elif s_norm in ("FAILED", "PAYMENT_FAILED", "PAYMENT FAILED", "FAILED PAYMENTS"):
            query += " AND (status IN ('Payment Failed', 'PAYMENT_FAILED', 'FAILED') OR payment_status = 'Failed')"
        elif s_norm in ("REFUNDED", "REFUND_INITIATED", "REFUND INITIATED", "REFUND"):
            query += " AND (status IN ('Refunded', 'Refund Initiated', 'CANCELLED_REFUNDED') OR payment_status IN ('Refunded', 'Refund Initiated', 'REFUNDED'))"
        else:
            query += " AND (status = ? OR payment_status = ?)"
            params.extend([status, status])

    query += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    res = []
    for r in rows:
        d = dict(r)
        if not d.get("reason_for_consultation"):
            d["reason_for_consultation"] = d.get("notes", "")
        res.append(d)
    return res

def update_appointment(app_id, fields):
    conn = get_db()
    cursor = conn.cursor()
    
    set_clauses = []
    params = []
    allowed_cols = (
        "status", "payment_status", "payment_method", "transaction_id",
        "appointment_date", "time_slot", "notes", "reason_for_consultation",
        "order_id", "razorpay_payment_id", "razorpay_signature",
        "refund_id", "refund_amount", "refund_status", "refund_reason"
    )
    for k, v in fields.items():
        if k in allowed_cols:
            set_clauses.append(f"{k} = ?")
            params.append(v)
            if k == "reason_for_consultation" and "notes" not in fields:
                set_clauses.append("notes = ?")
                params.append(v)

    if not set_clauses:
        conn.close()
        return get_appointment(app_id)

    set_clauses.append("updated_at = CURRENT_TIMESTAMP")
    sql = f"UPDATE appointments SET {', '.join(set_clauses)} WHERE id = ?"
    params.append(app_id)

    cursor.execute(sql, params)
    conn.commit()
    conn.close()
    return get_appointment(app_id)

def record_payment(appointment_id, amount, payment_method, provider, transaction_ref, payer_details=None, status="SUCCESS"):
    conn = get_db()
    cursor = conn.cursor()

    import uuid
    unique_suffix = uuid.uuid4().hex[:8].upper()
    pay_id = f"PAY-{datetime.now().strftime('%y%m%d')}-{unique_suffix}"
    receipt_no = f"RCP-{datetime.now().strftime('%Y%m')}-{unique_suffix}"

    cursor.execute("""
        INSERT INTO payments (
            id, appointment_id, amount, currency, payment_method, provider,
            status, transaction_ref, payer_details, receipt_number
        ) VALUES (?, ?, ?, 'INR', ?, ?, ?, ?, ?, ?)
    """, (
        pay_id,
        appointment_id,
        float(amount),
        payment_method,
        provider,
        status,
        transaction_ref,
        json.dumps(payer_details) if payer_details else None,
        receipt_no
    ))

    # Also update appointment payment status
    cursor.execute("SELECT status, appointment_date, consultation_mode, time_slot FROM appointments WHERE id = ?", (appointment_id,))
    cur_row = cursor.fetchone()
    current_status = cur_row["status"] if cur_row else "AWAITING_DOCTOR_APPROVAL"

    if payment_method == "cash_at_clinic":
        new_app_status = current_status if current_status == "CONFIRMED" else "AWAITING_DOCTOR_APPROVAL"
        new_pay_status = "PAY_AT_CLINIC"
    elif status == "SUCCESS":
        new_app_status = "CONFIRMED"
        new_pay_status = "PAID"
    else:
        new_app_status = "PENDING"
        new_pay_status = status

    cursor.execute("""
        UPDATE appointments 
        SET payment_status = ?, payment_method = ?, transaction_id = ?, status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (new_pay_status, payment_method, transaction_ref or pay_id, new_app_status, appointment_id))

    conn.commit()
    conn.close()

    # Link slot booking in doctor schedule when confirmed
    if new_app_status == "CONFIRMED" and cur_row:
        book_slot(cur_row["appointment_date"], cur_row["consultation_mode"], cur_row["time_slot"], appointment_id)

    return {
        "payment_id": pay_id,
        "receipt_number": receipt_no,
        "amount": amount,
        "currency": "INR",
        "status": status,
        "payment_method": payment_method,
        "transaction_ref": transaction_ref
    }

def get_payments_for_appointment(appointment_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM payments WHERE appointment_id = ? ORDER BY created_at DESC", (appointment_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_payment_by_id_or_ref(ref):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.*, a.patient_name, a.phone, a.email, a.consultation_mode, a.appointment_date, a.time_slot, a.health_concern
        FROM payments p
        JOIN appointments a ON p.appointment_id = a.id
        WHERE p.id = ? OR p.receipt_number = ? OR p.transaction_ref = ? OR p.appointment_id = ?
        ORDER BY p.created_at DESC LIMIT 1
    """, (ref, ref, ref, ref))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def create_contact(name, phone, email, subject, message):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO contacts (name, phone, email, subject, message)
        VALUES (?, ?, ?, ?, ?)
    """, (name.strip(), phone.strip(), (email or "").strip(), (subject or "General Inquiry").strip(), message.strip()))
    cid = cursor.lastrowid
    conn.commit()
    conn.close()
    return cid

def get_contacts(limit=50):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def save_assessment(assessment_id, phone, name, a_type, data):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO assessments (id, patient_phone, patient_name, assessment_type, results_json)
        VALUES (?, ?, ?, ?, ?)
    """, (assessment_id, phone, name, a_type, json.dumps(data)))
    conn.commit()
    conn.close()

def get_stats():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM appointments")
    total_appointments = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM appointments 
        WHERE status IN ('Pending Payment', 'PENDING', 'PENDING_PAYMENT', 'AWAITING_DOCTOR_APPROVAL') 
           OR payment_status IN ('Created', 'PENDING', 'Pending')
    """)
    pending_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status = 'Confirmed'")
    confirmed_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status = 'Completed'")
    completed_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status LIKE 'Cancel%'")
    cancelled_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status IN ('Payment Failed', 'FAILED') OR payment_status = 'Failed'")
    failed_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status IN ('Refunded', 'Refund Initiated', 'CANCELLED_REFUNDED') OR payment_status IN ('Refunded', 'Refund Initiated')")
    refunded_appointments = cursor.fetchone()[0]

    # REVENUE CALCULATIONS: Strictly ONLY verified successful payments
    cursor.execute("SELECT COUNT(*) FROM payments WHERE status = 'SUCCESS'")
    total_successful_payments = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(p.amount), 0.0)
        FROM payments p
        JOIN appointments a ON p.appointment_id = a.id
        WHERE p.status = 'SUCCESS' AND a.consultation_mode LIKE '%Online%'
    """)
    total_online_revenue = float(cursor.fetchone()[0])

    cursor.execute("""
        SELECT COALESCE(SUM(p.amount), 0.0)
        FROM payments p
        JOIN appointments a ON p.appointment_id = a.id
        WHERE p.status = 'SUCCESS' AND (a.consultation_mode LIKE '%In-Person%' OR a.consultation_mode LIKE '%Clinic%')
    """)
    total_clinic_revenue = float(cursor.fetchone()[0])

    cursor.execute("SELECT COALESCE(SUM(amount), 0.0) FROM payments WHERE status = 'SUCCESS'")
    total_revenue = float(cursor.fetchone()[0])

    # Today's Revenue (payments verified today)
    today_str = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("SELECT COALESCE(SUM(amount), 0.0) FROM payments WHERE status = 'SUCCESS' AND DATE(created_at) = ?", (today_str,))
    today_revenue = float(cursor.fetchone()[0])

    # This Month's Revenue
    month_str = datetime.now().strftime("%Y-%m")
    cursor.execute("SELECT COALESCE(SUM(amount), 0.0) FROM payments WHERE status = 'SUCCESS' AND strftime('%Y-%m', created_at) = ?", (month_str,))
    this_month_revenue = float(cursor.fetchone()[0])

    # Total Refunds processed
    cursor.execute("SELECT COALESCE(SUM(amount), 0.0) FROM refunds WHERE status = 'PROCESSED'")
    total_refunds = float(cursor.fetchone()[0])

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE consultation_mode LIKE '%Online%'")
    online_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE consultation_mode LIKE '%In-Person%' OR consultation_mode LIKE '%Clinic%'")
    in_person_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM contacts")
    total_contacts = cursor.fetchone()[0]

    conn.close()
    return {
        "total_appointments": total_appointments,
        "pending_appointments": pending_appointments,
        "confirmed_appointments": confirmed_appointments,
        "completed_appointments": completed_appointments,
        "cancelled_appointments": cancelled_appointments,
        "failed_appointments": failed_appointments,
        "refunded_appointments": refunded_appointments,
        "total_successful_payments": total_successful_payments,
        "total_online_revenue": total_online_revenue,
        "total_clinic_revenue": total_clinic_revenue,
        "today_revenue": today_revenue,
        "this_month_revenue": this_month_revenue,
        "total_refunds": total_refunds,
        "total_revenue": total_revenue,
        "online_count": online_count,
        "in_person_count": in_person_count,
        "total_contacts": total_contacts
    }

# ============================================================
# DOCTOR WEEKLY SCHEDULE & SLOT MANAGEMENT
# ============================================================

DEFAULT_SLOTS_ONLINE = [
    "02:00 PM – 02:30 PM",
    "02:30 PM – 03:00 PM",
    "03:00 PM – 03:30 PM",
    "03:30 PM – 04:00 PM",
    "07:00 PM – 07:30 PM",
    "07:30 PM – 08:00 PM",
    "08:00 PM – 08:30 PM",
    "08:30 PM – 09:00 PM"
]

DEFAULT_SLOTS_OFFLINE = [
    "09:30 AM – 10:00 AM",
    "10:00 AM – 10:30 AM",
    "10:30 AM – 11:00 AM",
    "11:00 AM – 11:30 AM",
    "11:30 AM – 12:00 PM",
    "05:00 PM – 05:30 PM",
    "05:30 PM – 06:00 PM",
    "06:00 PM – 06:30 PM",
    "06:30 PM – 07:00 PM"
]

def normalize_slot_mode(mode):
    if not mode:
        return "online"
    m = str(mode).lower()
    return "online" if "online" in m else "offline"

def clean_expired_reservations():
    """Removes expired temporary slot reservations (default 15 minutes) and marks stale pending bookings as Expired."""
    now = time.time()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT appointment_id FROM slot_reservations WHERE expires_at < ?", (now,))
    expired_rows = cursor.fetchall()
    for row in expired_rows:
        aid = row["appointment_id"]
        cursor.execute("""
            UPDATE appointments
            SET status = 'Expired', updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND status IN ('Pending Payment', 'PENDING', 'PENDING_PAYMENT')
        """, (aid,))
    cursor.execute("DELETE FROM slot_reservations WHERE expires_at < ?", (now,))
    conn.commit()
    conn.close()

def reserve_slot(slot_date, mode, time_slot, appointment_id, session_token=None, duration_seconds=900):
    """
    Temporarily reserves a time slot for 15 minutes while the patient proceeds through checkout.
    Uses database-level isolation to prevent race conditions and double booking.
    """
    clean_expired_reservations()
    norm_mode = normalize_slot_mode(mode)
    conn = get_db()
    cursor = conn.cursor()
    seed_slots_for_date_mode(cursor, slot_date, norm_mode)

    # 1. Check if slot is permanently booked in doctor_slots
    cursor.execute("""
        SELECT booked_appointment_id, is_available 
        FROM doctor_slots 
        WHERE slot_date = ? AND mode = ? AND time_slot = ?
    """, (slot_date, norm_mode, time_slot))
    row = cursor.fetchone()
    if row:
        if not row["is_available"]:
            conn.close()
            return {"success": False, "error": "This slot is currently marked off by the doctor. Please select another slot."}
        if row["booked_appointment_id"] and row["booked_appointment_id"] != appointment_id:
            conn.close()
            return {"success": False, "error": "This slot is already booked and confirmed for another patient."}

    # 2. Check if an active confirmed appointment exists in appointments table
    cursor.execute("""
        SELECT id FROM appointments
        WHERE appointment_date = ? AND time_slot = ? AND status = 'Confirmed' AND id != ?
    """, (slot_date, time_slot, appointment_id))
    if cursor.fetchone():
        conn.close()
        return {"success": False, "error": "This slot is already booked and confirmed. Please choose an alternate slot."}

    # 3. Check if active temporary reservation exists for a DIFFERENT appointment
    now = time.time()
    cursor.execute("""
        SELECT appointment_id, expires_at FROM slot_reservations
        WHERE slot_date = ? AND mode = ? AND time_slot = ? AND expires_at > ?
    """, (slot_date, norm_mode, time_slot, now))
    active_res = cursor.fetchone()
    if active_res and active_res["appointment_id"] != appointment_id:
        conn.close()
        return {"success": False, "error": "This slot is temporarily reserved by another patient completing payment. Please select another slot."}

    # 4. Insert or update reservation
    res_id = f"RES-{int(now * 1000) % 10000000:07d}"
    expires_at = now + duration_seconds
    cursor.execute("""
        INSERT INTO slot_reservations (id, slot_date, mode, time_slot, appointment_id, session_token, expires_at, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(slot_date, mode, time_slot) DO UPDATE SET
            id = excluded.id,
            appointment_id = excluded.appointment_id,
            session_token = excluded.session_token,
            expires_at = excluded.expires_at,
            created_at = excluded.created_at
    """, (res_id, slot_date, norm_mode, time_slot, appointment_id, session_token, expires_at, now))

    conn.commit()
    conn.close()
    return {"success": True, "reservation_id": res_id, "expires_at": expires_at}

def release_slot_reservation(appointment_id):
    """Releases any temporary slot reservation held for this appointment."""
    if not appointment_id:
        return
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM slot_reservations WHERE appointment_id = ?", (appointment_id,))
    conn.commit()
    conn.close()

def confirm_slot_booking(slot_date, mode, time_slot, appointment_id):
    """Confirms permanent booking of slot upon verified successful payment."""
    release_slot_reservation(appointment_id)
    return book_slot(slot_date, mode, time_slot, appointment_id)

def seed_slots_for_date_mode(cursor, slot_date, mode):
    norm_mode = normalize_slot_mode(mode)
    cursor.execute("SELECT COUNT(*) FROM doctor_slots WHERE slot_date = ? AND mode = ?", (slot_date, norm_mode))
    if cursor.fetchone()[0] == 0:
        slots_list = DEFAULT_SLOTS_ONLINE if norm_mode == "online" else DEFAULT_SLOTS_OFFLINE
        for s in slots_list:
            slot_id = f"SLOT_{slot_date}_{norm_mode}_{s.replace(' ', '_').replace(':', '').replace('–', '-')}"
            cursor.execute("""
                INSERT OR IGNORE INTO doctor_slots (id, slot_date, mode, time_slot, is_available, booked_appointment_id)
                VALUES (?, ?, ?, ?, 1, NULL)
            """, (slot_id, slot_date, norm_mode, s))

def get_slots_for_date(slot_date, mode):
    clean_expired_reservations()
    norm_mode = normalize_slot_mode(mode)
    conn = get_db()
    cursor = conn.cursor()
    seed_slots_for_date_mode(cursor, slot_date, norm_mode)
    conn.commit()

    cursor.execute("""
        SELECT ds.*, a.patient_name, a.status as appointment_status, a.phone as patient_phone
        FROM doctor_slots ds
        LEFT JOIN appointments a ON ds.booked_appointment_id = a.id
        WHERE ds.slot_date = ? AND ds.mode = ?
        ORDER BY ds.rowid ASC
    """, (slot_date, norm_mode))
    rows = cursor.fetchall()

    # Active confirmed appointments in `appointments` table for this date
    active_apps = {}
    cursor.execute("""
        SELECT id, patient_name, phone, time_slot, status
        FROM appointments
        WHERE appointment_date = ? AND status IN ('Confirmed', 'CONFIRMED', 'AWAITING_DOCTOR_APPROVAL')
    """, (slot_date,))
    for a in cursor.fetchall():
        active_apps[a["time_slot"]] = a

    # Active temporary reservations
    now = time.time()
    active_reservations = {}
    cursor.execute("""
        SELECT time_slot, appointment_id FROM slot_reservations
        WHERE slot_date = ? AND mode = ? AND expires_at > ?
    """, (slot_date, norm_mode, now))
    for r in cursor.fetchall():
        active_reservations[r["time_slot"]] = r["appointment_id"]

    result = []
    for r in rows:
        ts = r["time_slot"]
        booked_app = active_apps.get(ts)
        reserved_by = active_reservations.get(ts)
        is_booked = bool(r["booked_appointment_id"] or booked_app or reserved_by)
        app_id = r["booked_appointment_id"] or (booked_app["id"] if booked_app else reserved_by)
        p_name = r["patient_name"] or (booked_app["patient_name"] if booked_app else ("Reserved (Payment in progress)" if reserved_by else None))

        result.append({
            "id": r["id"],
            "slot_date": r["slot_date"],
            "mode": r["mode"],
            "time_slot": ts,
            "is_available": bool(r["is_available"]) and not bool(reserved_by),
            "is_booked": is_booked,
            "is_reserved": bool(reserved_by),
            "booked_appointment_id": app_id,
            "patient_name": p_name
        })

    conn.close()
    return result

def get_week_schedule(start_date_str=None):
    from datetime import timedelta
    if start_date_str:
        try:
            start_dt = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        except Exception:
            start_dt = date.today()
    else:
        start_dt = date.today()

    week_data = []
    days_map = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    for i in range(7):
        cur_date = start_dt + timedelta(days=i)
        cur_date_str = cur_date.strftime("%Y-%m-%d")
        day_name = days_map[cur_date.weekday()]

        online_slots = get_slots_for_date(cur_date_str, "online")
        offline_slots = get_slots_for_date(cur_date_str, "offline")

        online_avail = sum(1 for s in online_slots if s["is_available"] and not s["is_booked"])
        online_booked = sum(1 for s in online_slots if s["is_booked"])

        offline_avail = sum(1 for s in offline_slots if s["is_available"] and not s["is_booked"])
        offline_booked = sum(1 for s in offline_slots if s["is_booked"])

        week_data.append({
            "date": cur_date_str,
            "day_name": day_name,
            "formatted": cur_date.strftime("%d %b, %Y"),
            "is_today": (cur_date == date.today()),
            "online": {
                "total": len(online_slots),
                "available": online_avail,
                "booked": online_booked,
                "is_day_off": (online_avail == 0 and online_booked == 0),
                "slots": online_slots
            },
            "offline": {
                "total": len(offline_slots),
                "available": offline_avail,
                "booked": offline_booked,
                "is_day_off": (offline_avail == 0 and offline_booked == 0),
                "slots": offline_slots
            }
        })

    return week_data

def toggle_slot_availability(slot_date, mode, time_slot, is_available):
    norm_mode = normalize_slot_mode(mode)
    conn = get_db()
    cursor = conn.cursor()
    seed_slots_for_date_mode(cursor, slot_date, norm_mode)

    cursor.execute("""
        UPDATE doctor_slots
        SET is_available = ?
        WHERE slot_date = ? AND mode = ? AND time_slot = ?
    """, (1 if is_available else 0, slot_date, norm_mode, time_slot))
    conn.commit()
    conn.close()
    return True

def toggle_day_availability(slot_date, mode, is_available):
    norm_mode = normalize_slot_mode(mode)
    conn = get_db()
    cursor = conn.cursor()
    seed_slots_for_date_mode(cursor, slot_date, norm_mode)

    cursor.execute("""
        UPDATE doctor_slots
        SET is_available = ?
        WHERE slot_date = ? AND mode = ?
    """, (1 if is_available else 0, slot_date, norm_mode))
    conn.commit()
    conn.close()
    return True

def book_slot(slot_date, mode, time_slot, appointment_id):
    if not slot_date or not time_slot:
        return False
    norm_mode = normalize_slot_mode(mode)
    conn = get_db()
    cursor = conn.cursor()
    seed_slots_for_date_mode(cursor, slot_date, norm_mode)

    cursor.execute("""
        UPDATE doctor_slots
        SET booked_appointment_id = ?, is_available = 1
        WHERE slot_date = ? AND mode = ? AND time_slot = ?
    """, (appointment_id, slot_date, norm_mode, time_slot))
    conn.commit()
    conn.close()
    return True

def free_slot(appointment_id):
    if not appointment_id:
        return
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE doctor_slots
        SET booked_appointment_id = NULL
        WHERE booked_appointment_id = ?
    """, (appointment_id,))
    conn.commit()
    conn.close()

# ============================================================
# RAZORPAY PAYMENT, WEBHOOK & NOTIFICATION LOGS
# ============================================================

def record_razorpay_order(appointment_id, order_id, amount, currency="INR"):
    """Records generated Razorpay order ID against appointment and payments."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE appointments
        SET order_id = ?, status = 'Pending Payment', payment_status = 'Created', updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (order_id, appointment_id))

    pay_id = f"PAY-ORD-{order_id.replace('order_', '')}"
    cursor.execute("""
        INSERT INTO payments (id, appointment_id, amount, currency, payment_method, provider, status, order_id, created_at)
        VALUES (?, ?, ?, ?, 'razorpay', 'Razorpay Payments', 'Created', ?, CURRENT_TIMESTAMP)
        ON CONFLICT(id) DO UPDATE SET order_id = excluded.order_id, status = 'Created'
    """, (pay_id, appointment_id, float(amount), currency, order_id))

    conn.commit()
    conn.close()

def record_razorpay_success(appointment_id, order_id, payment_id, signature, payment_method="razorpay", payer_details=None):
    """
    Called ONLY after backend HMAC SHA256 cryptographic signature verification succeeds.
    Transitions appointment to Confirmed, payment to SUCCESS, locks slot, and logs receipt.
    """
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appointments WHERE id = ?", (appointment_id,))
    app = cursor.fetchone()
    if not app:
        conn.close()
        return None

    now_ts = time.time()
    receipt_no = f"RCP-{datetime.now().strftime('%Y%m')}-{appointment_id.replace('AP-', '')}"

    cursor.execute("""
        UPDATE appointments
        SET status = 'Confirmed',
            payment_status = 'Successful',
            transaction_id = ?,
            razorpay_payment_id = ?,
            razorpay_signature = ?,
            payment_method = ?,
            order_id = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (payment_id, payment_id, signature, payment_method, order_id, appointment_id))

    # Find or create payment row
    cursor.execute("SELECT id FROM payments WHERE appointment_id = ? AND (order_id = ? OR payment_id = ?)", (appointment_id, order_id, payment_id))
    existing_pay = cursor.fetchone()
    pay_db_id = existing_pay["id"] if existing_pay else f"PAY-{datetime.now().strftime('%y%m%d')}-{payment_id[-8:]}"

    cursor.execute("""
        INSERT INTO payments (
            id, appointment_id, amount, currency, payment_method, provider,
            status, transaction_ref, order_id, payment_id, signature,
            payer_details, receipt_number, verified_at, created_at
        ) VALUES (?, ?, ?, 'INR', ?, 'Razorpay', 'SUCCESS', ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(id) DO UPDATE SET
            status = 'SUCCESS',
            payment_method = excluded.payment_method,
            transaction_ref = excluded.transaction_ref,
            order_id = excluded.order_id,
            payment_id = excluded.payment_id,
            signature = excluded.signature,
            payer_details = excluded.payer_details,
            receipt_number = excluded.receipt_number,
            verified_at = excluded.verified_at
    """, (
        pay_db_id,
        appointment_id,
        float(app["fee"]),
        payment_method,
        payment_id,
        order_id,
        payment_id,
        signature,
        json.dumps(payer_details) if payer_details else None,
        receipt_no,
        now_ts
    ))

    conn.commit()
    conn.close()

    # Confirm slot in schedule & release temporary reservation
    confirm_slot_booking(app["appointment_date"], app["consultation_mode"], app["time_slot"], appointment_id)

    return get_appointment(appointment_id)

def record_razorpay_failure(appointment_id, order_id, error_code=None, error_desc=None):
    """Records payment failure, sets appointment to Payment Failed, and releases slot reservation."""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE appointments
        SET status = 'Payment Failed', payment_status = 'Failed', updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (appointment_id,))

    cursor.execute("""
        UPDATE payments
        SET status = 'FAILED', error_code = ?, error_description = ?
        WHERE appointment_id = ? AND order_id = ?
    """, (error_code, error_desc, appointment_id, order_id))

    conn.commit()
    conn.close()

    release_slot_reservation(appointment_id)

def is_webhook_event_processed(event_id):
    if not event_id:
        return False
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM webhook_events WHERE event_id = ?", (str(event_id).strip(),))
    row = cursor.fetchone()
    conn.close()
    return bool(row)

def record_webhook_event(event_id, event_type, payload, status="PROCESSED"):
    conn = get_db()
    cursor = conn.cursor()
    wid = f"WHE-{int(time.time()*1000)%10000000:07d}"
    cursor.execute("""
        INSERT OR IGNORE INTO webhook_events (id, event_id, event_type, payload, status, processed_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (wid, str(event_id).strip(), str(event_type).strip(), json.dumps(payload) if isinstance(payload, (dict, list)) else str(payload), status, time.time()))
    conn.commit()
    conn.close()

def is_email_already_sent(appointment_id, email_type):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id FROM email_logs WHERE appointment_id = ? AND email_type = ? AND status = 'SENT'
    """, (appointment_id, email_type))
    row = cursor.fetchone()
    conn.close()
    return bool(row)

def log_email(appointment_id, recipient, email_type, subject, status, error_message=None):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO email_logs (appointment_id, recipient, email_type, subject, status, error_message)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (appointment_id, recipient, email_type, subject, status, error_message))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at:", DB_PATH)
    print("Settings:", get_settings())
    print("Stats:", get_stats())
