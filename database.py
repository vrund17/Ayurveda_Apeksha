"""
Database management module for Dr. Apkesha Patel Ayurvedic Healthcare Platform.
Supports both PostgreSQL (via DATABASE_URL / Supabase / Neon for production/Vercel)
and SQLite (ayurveda.db for local development) through a unified, safe adapter.
"""

import sqlite3
import os
import re
import json
import time
import shutil
import secrets
import threading
import urllib.parse
from datetime import datetime, date, timedelta, timezone
from werkzeug.security import generate_password_hash, check_password_hash

IST = timezone(timedelta(hours=5, minutes=30))
_SQLITE_LOCK = threading.RLock()

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayurveda.db")
if os.environ.get("VERCEL") and not os.environ.get("AYURVEDA_DB_PATH"):
    TMP_DB_PATH = "/tmp/ayurveda.db"
    if not os.path.exists(TMP_DB_PATH) and os.path.exists(DEFAULT_DB_PATH):
        try:
            shutil.copy2(DEFAULT_DB_PATH, TMP_DB_PATH)
        except Exception:
            pass
    DB_PATH = TMP_DB_PATH
else:
    DB_PATH = os.environ.get("AYURVEDA_DB_PATH") or DEFAULT_DB_PATH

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

DEFAULT_SCHEDULE_CONFIG = {
    "online_days": [0, 1, 2, 3, 4, 5, 6],   # 0=Mon .. 6=Sun
    "offline_days": [0, 1, 2, 3, 4, 5, 6],  # Mon-Sun
    "online_slots": DEFAULT_SLOTS_ONLINE,
    "offline_slots": DEFAULT_SLOTS_OFFLINE,
    "slot_capacity": 1,
    "booking_window_days": 14
}

PLACEHOLDER_PAYMENT_VALUES = {
    "", "rzp_test_sample123", "test_secret_abc",
    "rzp_live_your_actual_key_id", "your_actual_razorpay_key_secret_never_expose_to_frontend"
}


ADMIN_REJECTED_WEAK_DEFAULT = False


def get_database_url():
    for var in ("DATABASE_URL", "POSTGRES_URL", "SUPABASE_DB_URL", "POSTGRES_PRISMA_URL"):
        raw = (os.environ.get(var) or "").strip()
        if not raw:
            continue
        m = re.search(r"(postgres(?:ql)?://[^\s'\"`]+)", raw)
        if m:
            return m.group(1)
    return ""


def _parse_pg_url_safe(db_url):
    """Safely parse postgres(ql):// URLs even if passwords contain brackets or unencoded characters."""
    if not db_url:
        return {"user": "", "password": "", "host": "", "port": 5432, "database": "postgres", "query": {}}
    stripped = re.sub(r"^postgres(?:ql)?://", "", str(db_url).strip(), flags=re.IGNORECASE)
    if "?" in stripped:
        before_q, q_str = stripped.split("?", 1)
        query = urllib.parse.parse_qs(q_str)
    else:
        before_q, query = stripped, {}

    if "/" in before_q:
        authority, path = before_q.split("/", 1)
    else:
        authority, path = before_q, "postgres"

    if "@" in authority:
        userinfo, hostport = authority.rsplit("@", 1)
        if ":" in userinfo:
            raw_user, raw_pass = userinfo.split(":", 1)
        else:
            raw_user, raw_pass = userinfo, ""
    else:
        raw_user, raw_pass, hostport = "", "", authority

    host = hostport
    port = 5432
    if hostport.startswith("[") and "]" in hostport:
        h_end = hostport.index("]")
        host = hostport[1:h_end]
        rest = hostport[h_end + 1:]
        if rest.startswith(":") and rest[1:].isdigit():
            port = int(rest[1:])
    elif ":" in hostport:
        h_part, p_part = hostport.rsplit(":", 1)
        host = h_part
        if p_part.isdigit():
            port = int(p_part)

    return {
        "user": urllib.parse.unquote(raw_user),
        "password": urllib.parse.unquote(raw_pass),
        "host": host.strip(),
        "port": port,
        "database": (path or "postgres").lstrip("/") or "postgres",
        "query": query,
    }


def get_env_diagnostics():
    db_env_present = any(bool((os.environ.get(var) or "").strip()) for var in ("DATABASE_URL", "POSTGRES_URL", "SUPABASE_DB_URL", "POSTGRES_PRISMA_URL"))
    db_url = get_database_url()
    admin_env_present = bool((os.environ.get("DOCTOR_ADMIN_USERNAME") or "").strip() and (os.environ.get("DOCTOR_ADMIN_PASSWORD") or "").strip())
    parsed_host = _parse_pg_url_safe(db_url)["host"].lower() if db_url else ""
    return {
        "database_env_present": db_env_present,
        "database_url_valid": bool(db_url),
        "database_placeholder_detected": ("[YOUR-DATABASE-PASSWORD]" in db_url or "[YOUR-PASSWORD]" in db_url) if db_url else False,
        "supabase_direct_ipv6_host": (parsed_host.startswith("db.") and parsed_host.endswith(".supabase.co")),
        "admin_env_present": admin_env_present,
        "admin_rejected_weak_default": ADMIN_REJECTED_WEAK_DEFAULT,
    }


def is_postgres():
    return bool(get_database_url())


def get_storage_info():
    if is_postgres():
        return {"backend": "postgresql", "persistent": True}
    if os.environ.get("VERCEL"):
        return {"backend": "sqlite_tmp", "persistent": False}
    return {"backend": "sqlite", "persistent": True}


def now_ist():
    return datetime.now(IST)


def today_ist_str():
    return now_ist().strftime("%Y-%m-%d")


class _CompatCursor:
    """Wraps SQLite or pg8000 cursor with consistent `?` placeholder and dict-row semantics."""

    def __init__(self, raw_cursor, pg_mode=False):
        self._cur = raw_cursor
        self._pg = pg_mode
        self.lastrowid = None

    def execute(self, sql, params=None):
        if params is None:
            params = ()
        if self._pg:
            sql_pg = sql.replace("?", "%s")
            self._cur.execute(sql_pg, tuple(params))
        else:
            self._cur.execute(sql, tuple(params))
            self.lastrowid = self._cur.lastrowid
        return self

    def fetchone(self):
        row = self._cur.fetchone()
        if row is None:
            return None
        if self._pg:
            cols = [d[0] for d in self._cur.description]
            return dict(zip(cols, row))
        return dict(row)

    def fetchall(self):
        rows = self._cur.fetchall()
        if not rows:
            return []
        if self._pg:
            cols = [d[0] for d in self._cur.description]
            return [dict(zip(cols, r)) for r in rows]
        return [dict(r) for r in rows]


class _CompatConnection:
    """Wraps SQLite or pg8000 connection with a unified interface."""

    def __init__(self, raw_conn, pg_mode=False):
        self._conn = raw_conn
        self._pg = pg_mode

    def cursor(self):
        return _CompatCursor(self._conn.cursor(), pg_mode=self._pg)

    def commit(self):
        self._conn.commit()

    def rollback(self):
        self._conn.rollback()

    def close(self):
        self._conn.close()


def _connect_pg(db_url):
    import pg8000.dbapi
    import ssl

    info = _parse_pg_url_safe(db_url)
    user = info["user"]
    password = info["password"]
    host = info["host"] or "localhost"
    port = info["port"]
    database = info["database"]
    query = info["query"]
    sslmode = (query.get("sslmode", ["require"])[0] or "").lower()

    ssl_context = None
    if sslmode not in ("disable", "allow") and host not in ("localhost", "127.0.0.1"):
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

    conn = pg8000.dbapi.connect(
        user=user,
        password=password,
        host=host,
        port=port,
        database=database,
        ssl_context=ssl_context,
        timeout=6
    )
    return _CompatConnection(conn, pg_mode=True)


def get_db():
    db_url = get_database_url()
    if db_url:
        return _connect_pg(db_url)
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout = 30000")
    conn.execute("PRAGMA foreign_keys = ON")
    return _CompatConnection(conn, pg_mode=False)


def _insert_ignore_sql(table, cols, pg_mode):
    col_str = ", ".join(cols)
    ph_str = ", ".join(["?"] * len(cols))
    if pg_mode:
        return f"INSERT INTO {table} ({col_str}) VALUES ({ph_str}) ON CONFLICT DO NOTHING"
    return f"INSERT OR IGNORE INTO {table} ({col_str}) VALUES ({ph_str})"


def init_db():
    pg_mode = is_postgres()
    conn = get_db()
    if not pg_mode:
        try:
            conn._conn.execute("PRAGMA journal_mode = WAL")
        except Exception:
            pass
    cursor = conn.cursor()

    serial_pk = "SERIAL PRIMARY KEY" if pg_mode else "INTEGER PRIMARY KEY AUTOINCREMENT"
    real_type = "DOUBLE PRECISION" if pg_mode else "REAL"
    ts_type = "TIMESTAMP DEFAULT CURRENT_TIMESTAMP" if pg_mode else "TEXT DEFAULT CURRENT_TIMESTAMP"

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS appointments (
        id TEXT PRIMARY KEY,
        patient_name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT,
        language TEXT DEFAULT 'English',
        consultation_mode TEXT NOT NULL,
        appointment_date TEXT NOT NULL,
        time_slot TEXT NOT NULL,
        patient_age INTEGER,
        patient_sex TEXT,
        patient_address TEXT,
        past_medical_history TEXT,
        comorbidities TEXT,
        current_medications TEXT,
        known_allergies TEXT,
        health_concern TEXT,
        notes TEXT,
        fee {real_type} NOT NULL,
        status TEXT DEFAULT 'Pending Payment',
        payment_status TEXT DEFAULT 'Created',
        payment_method TEXT,
        transaction_id TEXT,
        assessment_data TEXT,
        reason_for_consultation TEXT,
        order_id TEXT,
        razorpay_payment_id TEXT,
        razorpay_signature TEXT,
        refund_id TEXT,
        refund_amount {real_type},
        refund_status TEXT,
        refund_reason TEXT,
        created_at {ts_type},
        updated_at {ts_type}
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS payments (
        id TEXT PRIMARY KEY,
        appointment_id TEXT NOT NULL,
        amount {real_type} NOT NULL,
        currency TEXT DEFAULT 'INR',
        payment_method TEXT NOT NULL,
        provider TEXT DEFAULT 'Razorpay',
        status TEXT NOT NULL,
        transaction_ref TEXT,
        payer_details TEXT,
        receipt_number TEXT UNIQUE,
        order_id TEXT,
        payment_id TEXT,
        signature TEXT,
        error_code TEXT,
        error_description TEXT,
        verified_at {real_type},
        created_at {ts_type},
        FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS refunds (
        id TEXT PRIMARY KEY,
        appointment_id TEXT NOT NULL,
        payment_id TEXT,
        amount {real_type} NOT NULL,
        reason TEXT,
        status TEXT DEFAULT 'PROCESSED',
        transaction_ref TEXT,
        created_at {ts_type},
        FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE
    )
    """)

    # Ensure existing SQLite AND PostgreSQL tables have all required columns idempotently
    appt_migration_cols = [
        ("patient_age", "INTEGER"),
        ("patient_sex", "TEXT"),
        ("patient_address", "TEXT"),
        ("past_medical_history", "TEXT"),
        ("comorbidities", "TEXT"),
        ("current_medications", "TEXT"),
        ("known_allergies", "TEXT"),
        ("order_id", "TEXT"),
        ("razorpay_payment_id", "TEXT"),
        ("razorpay_signature", "TEXT"),
        ("reason_for_consultation", "TEXT"),
        ("refund_id", "TEXT"),
        ("refund_amount", real_type),
        ("refund_status", "TEXT"),
        ("refund_reason", "TEXT"),
    ]
    if pg_mode:
        for col_name, col_type in appt_migration_cols:
            cursor.execute(f"ALTER TABLE appointments ADD COLUMN IF NOT EXISTS {col_name} {col_type}")
    else:
        cursor.execute("PRAGMA table_info(appointments)")
        cols = [r["name"] for r in cursor.fetchall()]
        for col_name, col_type in appt_migration_cols:
            if col_name not in cols:
                cursor.execute(f"ALTER TABLE appointments ADD COLUMN {col_name} {col_type}")

        cursor.execute("PRAGMA table_info(payments)")
        p_cols = [r["name"] for r in cursor.fetchall()]
        for col_name, col_type in [
            ("order_id", "TEXT"),
            ("payment_id", "TEXT"),
            ("signature", "TEXT"),
            ("error_code", "TEXT"),
            ("error_description", "TEXT"),
            ("verified_at", "REAL"),
        ]:
            if col_name not in p_cols:
                cursor.execute(f"ALTER TABLE payments ADD COLUMN {col_name} {col_type}")

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS doctor_slots (
        id TEXT PRIMARY KEY,
        slot_date TEXT NOT NULL,
        mode TEXT NOT NULL,
        time_slot TEXT NOT NULL,
        is_available INTEGER DEFAULT 1,
        booked_appointment_id TEXT,
        created_at {ts_type},
        UNIQUE(slot_date, mode, time_slot)
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS slot_reservations (
        id TEXT PRIMARY KEY,
        slot_date TEXT NOT NULL,
        mode TEXT NOT NULL,
        time_slot TEXT NOT NULL,
        appointment_id TEXT NOT NULL,
        session_token TEXT,
        expires_at {real_type} NOT NULL,
        created_at {real_type} NOT NULL,
        UNIQUE(slot_date, mode, time_slot)
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS blocked_dates (
        id TEXT PRIMARY KEY,
        blocked_date TEXT NOT NULL,
        mode TEXT NOT NULL DEFAULT 'all',
        reason TEXT,
        created_at {ts_type},
        UNIQUE(blocked_date, mode)
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS webhook_events (
        id TEXT PRIMARY KEY,
        event_id TEXT UNIQUE,
        event_type TEXT NOT NULL,
        payload TEXT NOT NULL,
        status TEXT DEFAULT 'PROCESSED',
        processed_at {real_type} NOT NULL,
        created_at {ts_type}
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS email_logs (
        id {serial_pk},
        appointment_id TEXT NOT NULL,
        recipient TEXT NOT NULL,
        email_type TEXT NOT NULL,
        subject TEXT NOT NULL,
        status TEXT NOT NULL,
        error_message TEXT,
        sent_at {ts_type}
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS doctor_users (
        username TEXT PRIMARY KEY,
        password_hash TEXT NOT NULL,
        name TEXT NOT NULL,
        role TEXT DEFAULT 'doctor',
        created_at {ts_type},
        updated_at {ts_type}
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS doctor_sessions (
        token TEXT PRIMARY KEY,
        username TEXT NOT NULL,
        created_at {real_type} NOT NULL,
        expires_at {real_type} NOT NULL
    )
    """)

    # Performance & lookup indexes (idempotent across SQLite and PostgreSQL)
    for idx_sql in (
        "CREATE INDEX IF NOT EXISTS idx_appointments_date_mode ON appointments(appointment_date, consultation_mode)",
        "CREATE INDEX IF NOT EXISTS idx_appointments_phone ON appointments(phone)",
        "CREATE INDEX IF NOT EXISTS idx_appointments_status ON appointments(status)",
        "CREATE INDEX IF NOT EXISTS idx_payments_appointment ON payments(appointment_id)",
        "CREATE INDEX IF NOT EXISTS idx_payments_status ON payments(status)",
        "CREATE INDEX IF NOT EXISTS idx_reservations_expires ON slot_reservations(expires_at)",
        "CREATE INDEX IF NOT EXISTS idx_sessions_expires ON doctor_sessions(expires_at)",
        "CREATE INDEX IF NOT EXISTS idx_email_logs_lookup ON email_logs(appointment_id, email_type)",
    ):
        cursor.execute(idx_sql)

    # Initialize or cleanly update the single doctor account from environment variables.
    # Preserves existing account (updates username/password hash in place rather than duplicating).
    global ADMIN_REJECTED_WEAK_DEFAULT
    ADMIN_REJECTED_WEAK_DEFAULT = False
    import hashlib
    default_admin_user = (os.environ.get("DOCTOR_ADMIN_USERNAME") or "").strip()
    default_admin_pwd = (os.environ.get("DOCTOR_ADMIN_PASSWORD") or "").strip()
    if default_admin_user and default_admin_pwd:
        is_weak_default = (default_admin_user.lower() == "admin" and default_admin_pwd.lower() == "admin")
        if is_weak_default:
            ADMIN_REJECTED_WEAK_DEFAULT = True
        else:
            env_fp = hashlib.sha256(f"{default_admin_user}:{default_admin_pwd}".encode("utf-8")).hexdigest()
            cursor.execute("SELECT value FROM settings WHERE key = 'env_admin_fingerprint'")
            fp_row = cursor.fetchone()
            existing_fp = fp_row["value"] if fp_row else ""

            cursor.execute("SELECT username FROM doctor_users ORDER BY created_at ASC")
            existing_users = cursor.fetchall()

            if not existing_users:
                admin_hash = generate_password_hash(default_admin_pwd, method="pbkdf2:sha256")
                cursor.execute(
                    "INSERT INTO doctor_users (username, password_hash, name, role) VALUES (?, ?, 'Dr. Apkesha Patel', 'doctor')",
                    (default_admin_user, admin_hash)
                )
                cursor.execute("""
                    INSERT INTO settings (key, value) VALUES ('env_admin_fingerprint', ?)
                    ON CONFLICT(key) DO UPDATE SET value = excluded.value
                """, (env_fp,))
            elif existing_fp != env_fp:
                # Reset/sync the existing primary doctor account without creating duplicate rows
                primary_username = existing_users[0]["username"]
                admin_hash = generate_password_hash(default_admin_pwd, method="pbkdf2:sha256")
                if primary_username == default_admin_user:
                    cursor.execute(
                        "UPDATE doctor_users SET password_hash = ?, updated_at = CURRENT_TIMESTAMP WHERE username = ?",
                        (admin_hash, primary_username)
                    )
                else:
                    cursor.execute("DELETE FROM doctor_users WHERE username = ?", (primary_username,))
                    cursor.execute("""
                        INSERT INTO doctor_users (username, password_hash, name, role, updated_at)
                        VALUES (?, ?, 'Dr. Apkesha Patel', 'doctor', CURRENT_TIMESTAMP)
                        ON CONFLICT(username) DO UPDATE SET password_hash = excluded.password_hash, updated_at = CURRENT_TIMESTAMP
                    """, (default_admin_user, admin_hash))
                cursor.execute("""
                    INSERT INTO settings (key, value) VALUES ('env_admin_fingerprint', ?)
                    ON CONFLICT(key) DO UPDATE SET value = excluded.value
                """, (env_fp,))

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS contacts (
        id {serial_pk},
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT,
        subject TEXT,
        message TEXT NOT NULL,
        status TEXT DEFAULT 'NEW',
        created_at {ts_type}
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS assessments (
        id TEXT PRIMARY KEY,
        patient_phone TEXT,
        patient_name TEXT,
        assessment_type TEXT NOT NULL,
        results_json TEXT NOT NULL,
        created_at {ts_type}
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS testimonials (
        id {serial_pk},
        patient_name TEXT NOT NULL,
        phone TEXT,
        consultation_type TEXT NOT NULL,
        health_focus TEXT NOT NULL,
        rating INTEGER,
        message TEXT NOT NULL,
        consent_given INTEGER NOT NULL DEFAULT 1,
        show_name INTEGER NOT NULL DEFAULT 0,
        status TEXT NOT NULL DEFAULT 'PENDING',
        approved_at TEXT,
        created_at {ts_type}
    )
    """)

    if pg_mode:
        cursor.execute("ALTER TABLE testimonials ADD COLUMN IF NOT EXISTS show_name INTEGER NOT NULL DEFAULT 0")
    else:
        cursor.execute("PRAGMA table_info(testimonials)")
        t_cols = {row["name"] for row in cursor.fetchall()}
        if "show_name" not in t_cols:
            cursor.execute("ALTER TABLE testimonials ADD COLUMN show_name INTEGER NOT NULL DEFAULT 0")

    default_settings = {
        "doctor_name": "Dr. Apkesha Patel",
        "degree": "BAMS – Bachelor of Ayurvedic Medicine and Surgery",
        "title": "Ayurvedic Physician | AYUSH Medical Officer (Govt. Primary Health Centre, Gujarat)",
        "experience": "4+ Years of Professional Healthcare Experience",
        "phone": "+91 83476 75394",
        "whatsapp": "918347675394",
        "email": "apexapatel316@gmail.com",
        "online_fee": os.environ.get("ONLINE_CONSULTATION_FEE", "600"),
        "in_clinic_fee": os.environ.get("IN_CLINIC_CONSULTATION_FEE", "500"),
        "clinic_address": "Lunawada, Mahisagar, Gujarat 389230",
        "upi_id": "apexapatel316@okaxis",
        "upi_payee_name": "Dr Apkesha Patel Ayurveda",
        "merchant_code": "AYUR-LUNAWADA-01",
        "payment_policy": "required_all",
        "schedule_config": json.dumps(DEFAULT_SCHEDULE_CONFIG)
    }

    sql_ins_setting = _insert_ignore_sql("settings", ("key", "value"), pg_mode)
    for k, v in default_settings.items():
        cursor.execute(sql_ins_setting, (k, v))

    conn.commit()
    conn.close()


# ============================================================
# DOCTOR AUTHENTICATION & PATIENT DATA SECURITY
# ============================================================
def has_doctor_users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) AS cnt FROM doctor_users")
    cnt = cursor.fetchone()["cnt"]
    conn.close()
    return cnt > 0


def create_doctor_session(username="admin", duration_seconds=86400):
    token = f"DOC-SEC-{secrets.token_urlsafe(32)}"
    now = time.time()
    expires = now + duration_seconds
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM doctor_sessions WHERE expires_at < ?", (now,))
    cursor.execute(
        "INSERT INTO doctor_sessions (token, username, created_at, expires_at) VALUES (?, ?, ?, ?)",
        (token, username, now, expires)
    )
    conn.commit()
    conn.close()
    return token


def verify_doctor_session(token):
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
    return bool(row and row["expires_at"] > now)


def get_session_username(token):
    if not token:
        return None
    if str(token).startswith("Bearer "):
        token = str(token)[7:].strip()
    now = time.time()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT username, expires_at FROM doctor_sessions WHERE token = ?", (str(token).strip(),))
    row = cursor.fetchone()
    conn.close()
    if row and row["expires_at"] > now:
        return row["username"]
    return None


def revoke_doctor_session(token):
    if not token:
        return
    if str(token).startswith("Bearer "):
        token = str(token)[7:].strip()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM doctor_sessions WHERE token = ?", (str(token).strip(),))
    conn.commit()
    conn.close()


def revoke_other_doctor_sessions(username, keep_token=None):
    if not username:
        return
    clean_user = str(username).strip()
    keep = str(keep_token).strip() if keep_token else ""
    if keep.startswith("Bearer "):
        keep = keep[7:].strip()
    conn = get_db()
    cursor = conn.cursor()
    if keep:
        cursor.execute("DELETE FROM doctor_sessions WHERE username = ? AND token != ?", (clean_user, keep))
    else:
        cursor.execute("DELETE FROM doctor_sessions WHERE username = ?", (clean_user,))
    conn.commit()
    conn.close()


def verify_doctor_password(username, password):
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
    if not username or not new_password or len(new_password) < 8:
        return False
    pwd_hash = generate_password_hash(new_password, method="pbkdf2:sha256")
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


def _normalize_phone_last10(phone):
    digits = "".join(c for c in str(phone or "") if c.isdigit())
    if len(digits) < 10:
        return ""
    return digits[-10:]


def get_patient_appointment(app_id, phone):
    if not app_id or not phone:
        return None
    clean_id = str(app_id).strip()
    req_last10 = _normalize_phone_last10(phone)
    if not req_last10:
        return None

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments WHERE id = ?", (clean_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None

    app_dict = dict(row)
    if _normalize_phone_last10(app_dict.get("phone")) != req_last10:
        return None
    if not app_dict.get("reason_for_consultation"):
        app_dict["reason_for_consultation"] = app_dict.get("notes", "")
    return app_dict


# ============================================================
# SETTINGS & SCHEDULE CONFIG
# ============================================================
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
        val_str = json.dumps(v) if isinstance(v, (dict, list)) else str(v)
        cursor.execute("""
            INSERT INTO settings (key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
        """, (k, val_str))
    conn.commit()
    conn.close()


def get_schedule_config():
    settings = get_settings()
    raw = settings.get("schedule_config")
    cfg = dict(DEFAULT_SCHEDULE_CONFIG)
    if raw:
        try:
            parsed = json.loads(raw)
            if isinstance(parsed, dict):
                cfg.update(parsed)
        except Exception:
            pass
    if not isinstance(cfg.get("online_slots"), list) or not cfg["online_slots"]:
        cfg["online_slots"] = list(DEFAULT_SLOTS_ONLINE)
    if not isinstance(cfg.get("offline_slots"), list) or not cfg["offline_slots"]:
        cfg["offline_slots"] = list(DEFAULT_SLOTS_OFFLINE)
    if not isinstance(cfg.get("online_days"), list):
        cfg["online_days"] = [0, 1, 2, 3, 4, 5, 6]
    if not isinstance(cfg.get("offline_days"), list):
        cfg["offline_days"] = [0, 1, 2, 3, 4, 5, 6]
    try:
        cfg["slot_capacity"] = max(1, int(cfg.get("slot_capacity", 1)))
    except Exception:
        cfg["slot_capacity"] = 1
    try:
        cfg["booking_window_days"] = max(1, min(60, int(cfg.get("booking_window_days", 14))))
    except Exception:
        cfg["booking_window_days"] = 14
    return cfg


def update_schedule_config(new_cfg):
    current = get_schedule_config()
    for key in ("online_days", "offline_days", "online_slots", "offline_slots", "slot_capacity", "booking_window_days"):
        if key in new_cfg:
            current[key] = new_cfg[key]
    current["slot_capacity"] = max(1, int(current.get("slot_capacity", 1)))
    current["booking_window_days"] = max(1, min(60, int(current.get("booking_window_days", 14))))
    update_settings({"schedule_config": current})
    return current


def get_blocked_dates():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM blocked_dates ORDER BY blocked_date ASC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def add_blocked_date(blocked_date, mode="all", reason=""):
    norm_mode = "all" if mode == "all" else normalize_slot_mode(mode)
    bid = f"BLK_{blocked_date}_{norm_mode}"
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO blocked_dates (id, blocked_date, mode, reason)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(blocked_date, mode) DO UPDATE SET reason = excluded.reason
    """, (bid, blocked_date, norm_mode, reason or "Doctor unavailable"))
    conn.commit()
    conn.close()
    return bid


def remove_blocked_date(blocked_date, mode=None):
    conn = get_db()
    cursor = conn.cursor()
    if mode:
        cursor.execute("DELETE FROM blocked_dates WHERE blocked_date = ? AND mode = ?", (blocked_date, mode))
    else:
        cursor.execute("DELETE FROM blocked_dates WHERE blocked_date = ?", (blocked_date,))
    conn.commit()
    conn.close()


def is_date_blocked(slot_date, mode):
    norm_mode = normalize_slot_mode(mode)
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT reason FROM blocked_dates WHERE blocked_date = ? AND mode IN ('all', ?)",
        (slot_date, norm_mode)
    )
    row = cursor.fetchone()
    conn.close()
    return row["reason"] if row else None


# ============================================================
# APPOINTMENTS CRUD & WORKFLOWS
# ============================================================
def _mode_matches(db_mode, target_norm_mode):
    return normalize_slot_mode(db_mode) == target_norm_mode


def create_appointment(data):
    if not is_postgres():
        with _SQLITE_LOCK:
            return _create_appointment_impl(data)
    return _create_appointment_impl(data)


def _serialize_intake_json(val):
    if val is None or val == "":
        return None
    if isinstance(val, str):
        return val
    return json.dumps(val, ensure_ascii=False)


def _create_appointment_impl(data):
    conn = get_db()
    cursor = conn.cursor()

    app_id = data.get("id")
    if not app_id:
        app_id = f"AP-{secrets.randbelow(90000000) + 10000000}"

    fee = float(data.get("fee", 600.0 if "online" in str(data.get("consultation_mode", "")).lower() else 500.0))
    status = data.get("status", "Pending Payment")
    payment_status = data.get("payment_status", "Created")
    reason = (data.get("reason_for_consultation") or data.get("notes") or "").strip()

    raw_age = data.get("patient_age")
    try:
        patient_age = int(raw_age) if raw_age is not None and str(raw_age).strip() != "" else None
    except Exception:
        patient_age = None

    cursor.execute("""
        INSERT INTO appointments (
            id, patient_name, phone, email, language, consultation_mode,
            appointment_date, time_slot,
            patient_age, patient_sex, patient_address,
            past_medical_history, comorbidities, current_medications, known_allergies,
            health_concern, notes, fee,
            status, payment_status, payment_method, transaction_id, assessment_data,
            reason_for_consultation, order_id
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        app_id,
        data.get("patient_name", "").strip(),
        data.get("phone", "").strip(),
        data.get("email", "").strip(),
        data.get("language", "English"),
        data.get("consultation_mode", "Online Video Call"),
        data.get("appointment_date"),
        data.get("time_slot"),
        patient_age,
        (data.get("patient_sex") or "").strip() or None,
        (data.get("patient_address") or "").strip() or None,
        _serialize_intake_json(data.get("past_medical_history")),
        _serialize_intake_json(data.get("comorbidities")),
        (data.get("current_medications") or "").strip() or None,
        _serialize_intake_json(data.get("known_allergies")),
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


def get_appointments(phone=None, date_filter=None, status=None, mode_filter=None, search=None, limit=500):
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM appointments WHERE 1=1"
    params = []

    if phone:
        clean_p = "".join(c for c in phone if c.isdigit())
        if len(clean_p) >= 10:
            query += " AND phone LIKE ?"
            params.append(f"%{clean_p[-10:]}%")
        else:
            query += " AND phone LIKE ?"
            params.append(f"%{phone}%")

    if date_filter:
        query += " AND appointment_date = ?"
        params.append(date_filter)

    if mode_filter:
        mf = mode_filter.lower().strip()
        if "online" in mf:
            query += " AND LOWER(consultation_mode) LIKE '%online%'"
        elif "in-person" in mf or "clinic" in mf or "offline" in mf:
            query += " AND (LOWER(consultation_mode) LIKE '%in-person%' OR LOWER(consultation_mode) LIKE '%clinic%')"

    if status and str(status).upper() not in ("ALL", "ALL APPOINTMENTS", ""):
        s_norm = str(status).upper().strip()
        if s_norm in ("PENDING", "PENDING_PAYMENT", "PENDING PAYMENT", "AWAITING_DOCTOR_APPROVAL"):
            query += " AND (status IN ('Pending Payment', 'PENDING', 'PENDING_PAYMENT', 'AWAITING_DOCTOR_APPROVAL') OR payment_status IN ('Created', 'PENDING', 'Pending'))"
        elif s_norm in ("CONFIRMED",):
            query += " AND status IN ('Confirmed', 'CONFIRMED')"
        elif s_norm in ("COMPLETED",):
            query += " AND status IN ('Completed', 'COMPLETED')"
        elif s_norm in ("CANCELLED",):
            query += " AND (status LIKE 'Cancel%' OR status LIKE 'CANCEL%' OR payment_status = 'CANCELLED')"
        elif s_norm in ("FAILED", "PAYMENT_FAILED", "PAYMENT FAILED", "FAILED PAYMENTS"):
            query += " AND (status IN ('Payment Failed', 'PAYMENT_FAILED', 'FAILED', 'Payment Cancelled') OR payment_status IN ('Failed', 'Cancelled'))"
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
    search_q = (search or "").lower().strip()
    for r in rows:
        d = dict(r)
        if not d.get("reason_for_consultation"):
            d["reason_for_consultation"] = d.get("notes", "")
        if search_q:
            haystack = " ".join([
                str(d.get("id", "")),
                str(d.get("patient_name", "")),
                str(d.get("phone", "")),
                str(d.get("email", ""))
            ]).lower()
            if search_q not in haystack:
                continue
        res.append(d)
    return res


def update_appointment(app_id, fields):
    existing = get_appointment(app_id)
    if not existing:
        return None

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
        return existing

    set_clauses.append("updated_at = CURRENT_TIMESTAMP")
    sql = f"UPDATE appointments SET {', '.join(set_clauses)} WHERE id = ?"
    params.append(existing["id"])

    cursor.execute(sql, params)
    conn.commit()
    conn.close()

    updated = get_appointment(existing["id"])

    # Sync doctor_slots when status or schedule changes
    new_status = (updated.get("status") or "").lower()
    if "cancel" in new_status or new_status in ("refunded", "payment failed", "payment cancelled", "expired"):
        free_slot(existing["id"])
        release_slot_reservation(existing["id"])
    elif ("appointment_date" in fields or "time_slot" in fields) and new_status in ("confirmed", "awaiting_doctor_approval"):
        free_slot(existing["id"])
        book_slot(updated["appointment_date"], updated["consultation_mode"], updated["time_slot"], existing["id"])
    elif new_status == "confirmed":
        book_slot(updated["appointment_date"], updated["consultation_mode"], updated["time_slot"], existing["id"])

    return updated


def reschedule_appointment(app_id, new_date, new_slot):
    app = get_appointment(app_id)
    if not app:
        return {"success": False, "error": "Appointment not found"}

    norm_mode = normalize_slot_mode(app["consultation_mode"])
    slots = get_slots_for_date(new_date, norm_mode)
    target = next((s for s in slots if s["time_slot"] == new_slot), None)
    if target and (not target["is_available"] or (target["is_booked"] and target["booked_appointment_id"] != app["id"])):
        return {"success": False, "error": "Selected slot is unavailable or already booked."}

    free_slot(app["id"])
    release_slot_reservation(app["id"])

    updated = update_appointment(app["id"], {
        "appointment_date": new_date,
        "time_slot": new_slot
    })
    if (updated.get("status") or "").lower() in ("confirmed", "awaiting_doctor_approval"):
        book_slot(new_date, app["consultation_mode"], new_slot, app["id"])

    return {"success": True, "appointment": updated}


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

    cursor.execute(
        "SELECT id, transaction_ref, payment_id FROM payments WHERE appointment_id = ? AND status = 'SUCCESS' ORDER BY created_at DESC LIMIT 1",
        (app["id"],)
    )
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

    free_slot(app["id"])
    release_slot_reservation(app["id"])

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
        is_paid = (app.get("payment_status") or "").lower() in ("paid", "successful", "success")
        if is_paid:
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
            updated = update_appointment(app["id"], {
                "status": "Cancelled",
                "notes": (app.get("notes") or "") + (f" [Cancelled: {reason}]" if reason else "")
            })
            return {
                "success": True,
                "action": "cancelled",
                "status": "Cancelled",
                "appointment": updated,
                "message": f"Appointment {app['id']} cancelled and slot freed."
            }
    else:
        return {"success": False, "error": f"Unknown action: {action}"}


def record_payment(appointment_id, amount, payment_method, provider, transaction_ref, payer_details=None, status="SUCCESS"):
    conn = get_db()
    cursor = conn.cursor()

    import uuid
    unique_suffix = uuid.uuid4().hex[:8].upper()
    pay_id = f"PAY-{now_ist().strftime('%y%m%d')}-{unique_suffix}"
    receipt_no = f"RCP-{now_ist().strftime('%Y%m')}-{unique_suffix}"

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

    cursor.execute("SELECT status, appointment_date, consultation_mode, time_slot FROM appointments WHERE id = ?", (appointment_id,))
    cur_row = cursor.fetchone()

    if payment_method == "cash_at_clinic":
        new_app_status = "Confirmed" if (cur_row and str(cur_row["status"]).lower() == "confirmed") else "AWAITING_DOCTOR_APPROVAL"
        new_pay_status = "PAY_AT_CLINIC"
    elif status == "SUCCESS":
        new_app_status = "Confirmed"
        new_pay_status = "Successful"
    else:
        new_app_status = "Pending Payment"
        new_pay_status = status

    cursor.execute("""
        UPDATE appointments 
        SET payment_status = ?, payment_method = ?, transaction_id = ?, status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (new_pay_status, payment_method, transaction_ref or pay_id, new_app_status, appointment_id))

    conn.commit()
    conn.close()

    if new_app_status in ("Confirmed", "AWAITING_DOCTOR_APPROVAL") and cur_row:
        confirm_slot_booking(cur_row["appointment_date"], cur_row["consultation_mode"], cur_row["time_slot"], appointment_id)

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


def get_all_payments(status_filter=None, limit=300):
    conn = get_db()
    cursor = conn.cursor()
    query = """
        SELECT p.*, a.patient_name, a.phone, a.email, a.consultation_mode, a.appointment_date, a.time_slot, a.status AS appointment_status
        FROM payments p
        LEFT JOIN appointments a ON p.appointment_id = a.id
        WHERE 1=1
    """
    params = []
    if status_filter:
        query += " AND UPPER(p.status) = UPPER(?)"
        params.append(status_filter)
    query += " ORDER BY p.created_at DESC LIMIT ?"
    params.append(limit)
    cursor.execute(query, params)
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


def get_patients_summary(search=None):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments ORDER BY appointment_date DESC, created_at DESC")
    rows = cursor.fetchall()
    conn.close()

    patients_map = {}
    for r in rows:
        key = _normalize_phone_last10(r["phone"]) or (r["patient_name"] or "").strip().lower()
        if not key:
            continue
        if key not in patients_map:
            patients_map[key] = {
                "patient_key": key,
                "patient_name": r["patient_name"],
                "phone": r["phone"],
                "email": r["email"] or "",
                "language": r["language"] or "English",
                "patient_age": r.get("patient_age"),
                "patient_sex": r.get("patient_sex") or "",
                "patient_address": r.get("patient_address") or "",
                "past_medical_history": r.get("past_medical_history") or "",
                "comorbidities": r.get("comorbidities") or "",
                "current_medications": r.get("current_medications") or "",
                "known_allergies": r.get("known_allergies") or "",
                "total_appointments": 0,
                "completed_appointments": 0,
                "last_consultation_date": r["appointment_date"],
                "consultation_types": set(),
                "latest_payment_status": r["payment_status"],
                "total_paid": 0.0,
                "appointments": []
            }
        p = patients_map[key]
        if p.get("patient_age") is None and r.get("patient_age") is not None:
            p["patient_age"] = r.get("patient_age")
        if not p.get("patient_sex") and r.get("patient_sex"):
            p["patient_sex"] = r.get("patient_sex")
        if not p.get("patient_address") and r.get("patient_address"):
            p["patient_address"] = r.get("patient_address")
        p["total_appointments"] += 1
        if (r["status"] or "").lower() == "completed":
            p["completed_appointments"] += 1
        if r["email"] and not p["email"]:
            p["email"] = r["email"]
        p["consultation_types"].add(r["consultation_mode"])
        if (r["payment_status"] or "").lower() in ("paid", "successful", "success"):
            p["total_paid"] += float(r["fee"] or 0)
        p["appointments"].append({
            "id": r["id"],
            "appointment_date": r["appointment_date"],
            "time_slot": r["time_slot"],
            "consultation_mode": r["consultation_mode"],
            "status": r["status"],
            "payment_status": r["payment_status"],
            "fee": r["fee"],
            "patient_age": r.get("patient_age"),
            "patient_sex": r.get("patient_sex") or "",
            "patient_address": r.get("patient_address") or "",
            "past_medical_history": r.get("past_medical_history") or "",
            "comorbidities": r.get("comorbidities") or "",
            "current_medications": r.get("current_medications") or "",
            "known_allergies": r.get("known_allergies") or "",
            "reason_for_consultation": r["reason_for_consultation"] or r["notes"] or ""
        })

    q = (search or "").lower().strip()
    result = []
    for p in patients_map.values():
        p["consultation_types"] = sorted(p["consultation_types"])
        if q:
            hay = f"{p['patient_name']} {p['phone']} {p['email']}".lower()
            if q not in hay:
                continue
        result.append(p)
    result.sort(key=lambda x: x["last_consultation_date"] or "", reverse=True)
    return result


def create_contact(name, phone, email, subject, message):
    pg_mode = is_postgres()
    conn = get_db()
    cursor = conn.cursor()
    if pg_mode:
        cursor.execute(
            "INSERT INTO contacts (name, phone, email, subject, message) VALUES (?, ?, ?, ?, ?) RETURNING id",
            (name.strip(), phone.strip(), (email or "").strip(), (subject or "General Inquiry").strip(), message.strip())
        )
        cid = cursor.fetchone()["id"]
    else:
        cursor.execute(
            "INSERT INTO contacts (name, phone, email, subject, message) VALUES (?, ?, ?, ?, ?)",
            (name.strip(), phone.strip(), (email or "").strip(), (subject or "General Inquiry").strip(), message.strip())
        )
        cid = cursor.lastrowid
    conn.commit()
    conn.close()
    return cid


def get_contacts(limit=100):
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
        INSERT INTO assessments (id, patient_phone, patient_name, assessment_type, results_json)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET results_json = excluded.results_json
    """, (assessment_id, phone, name, a_type, json.dumps(data)))
    conn.commit()
    conn.close()


def _extract_date_prefix(val):
    if val is None:
        return ""
    s = str(val).strip()
    return s[:10]


def get_stats():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id, consultation_mode, appointment_date, fee, status, payment_status FROM appointments")
    apps = cursor.fetchall()

    cursor.execute("SELECT id, appointment_id, amount, status, created_at FROM payments")
    pays = cursor.fetchall()

    cursor.execute("SELECT amount, status FROM refunds")
    refunds = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) AS cnt FROM contacts")
    total_contacts = cursor.fetchone()["cnt"]
    conn.close()

    today_str = today_ist_str()
    month_str = today_str[:7]

    app_mode_map = {a["id"]: (a["consultation_mode"] or "") for a in apps}

    total_appointments = len(apps)
    today_appointments = 0
    upcoming_appointments = 0
    pending_appointments = 0
    confirmed_appointments = 0
    completed_appointments = 0
    cancelled_appointments = 0
    failed_appointments = 0
    refunded_appointments = 0
    online_count = 0
    in_person_count = 0

    for a in apps:
        st = (a["status"] or "").strip()
        stl = st.lower()
        psl = (a["payment_status"] or "").strip().lower()
        adate = _extract_date_prefix(a["appointment_date"])
        mode = (a["consultation_mode"] or "").lower()

        if "online" in mode:
            online_count += 1
        elif "in-person" in mode or "clinic" in mode or "offline" in mode:
            in_person_count += 1

        if stl == "confirmed":
            confirmed_appointments += 1
        elif stl == "completed":
            completed_appointments += 1
        elif "refund" in stl or "refund" in psl:
            refunded_appointments += 1
        elif "cancel" in stl:
            cancelled_appointments += 1
        elif "fail" in stl or psl == "failed":
            failed_appointments += 1
        elif stl in ("pending payment", "pending", "pending_payment", "awaiting_doctor_approval", "pending confirmation") or psl in ("created", "pending"):
            pending_appointments += 1

        if adate == today_str and "cancel" not in stl and stl not in ("expired", "payment failed", "payment cancelled", "refunded", "cancelled_refunded"):
            today_appointments += 1
        if adate >= today_str and stl in ("confirmed", "pending payment", "pending", "awaiting_doctor_approval", "pending confirmation"):
            upcoming_appointments += 1

    # Revenue strictly from verified successful payments
    total_successful_payments = 0
    total_online_revenue = 0.0
    total_clinic_revenue = 0.0
    total_revenue = 0.0
    today_revenue = 0.0
    this_month_revenue = 0.0

    # Last 7 days trend for chart
    today_dt = now_ist().date()
    trend_days = [(today_dt - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(6, -1, -1)]
    daily_trend = {d: {"date": d, "label": datetime.strptime(d, "%Y-%m-%d").strftime("%d %b"), "appointments": 0, "revenue": 0.0} for d in trend_days}

    for a in apps:
        adate = _extract_date_prefix(a["appointment_date"])
        if adate in daily_trend and (a["status"] or "").lower() not in ("expired", "payment failed", "payment cancelled"):
            daily_trend[adate]["appointments"] += 1

    for p in pays:
        if (p["status"] or "").upper() != "SUCCESS":
            continue
        amt = float(p["amount"] or 0.0)
        total_successful_payments += 1
        total_revenue += amt

        m = app_mode_map.get(p["appointment_id"], "").lower()
        if "online" in m:
            total_online_revenue += amt
        elif "in-person" in m or "clinic" in m or "offline" in m:
            total_clinic_revenue += amt

        pdate = _extract_date_prefix(p["created_at"])
        if pdate == today_str:
            today_revenue += amt
        if pdate.startswith(month_str):
            this_month_revenue += amt
        if pdate in daily_trend:
            daily_trend[pdate]["revenue"] += amt

    total_refunds = sum(float(r["amount"] or 0.0) for r in refunds if (r["status"] or "").upper() == "PROCESSED")

    return {
        "total_appointments": total_appointments,
        "today_appointments": today_appointments,
        "upcoming_appointments": upcoming_appointments,
        "pending_appointments": pending_appointments,
        "confirmed_appointments": confirmed_appointments,
        "completed_appointments": completed_appointments,
        "cancelled_appointments": cancelled_appointments + refunded_appointments,
        "failed_appointments": failed_appointments,
        "refunded_appointments": refunded_appointments,
        "total_successful_payments": total_successful_payments,
        "total_online_revenue": total_online_revenue,
        "total_clinic_revenue": total_clinic_revenue,
        "today_revenue": today_revenue,
        "this_month_revenue": this_month_revenue,
        "total_refunds": total_refunds,
        "total_revenue": total_revenue,
        "net_revenue": max(0.0, total_revenue - total_refunds),
        "online_count": online_count,
        "in_person_count": in_person_count,
        "total_contacts": total_contacts,
        "daily_trend": [daily_trend[d] for d in trend_days]
    }


# ============================================================
# DOCTOR WEEKLY SCHEDULE & SLOT MANAGEMENT
# ============================================================
def normalize_slot_mode(mode):
    if not mode:
        return "online"
    m = str(mode).lower()
    return "online" if "online" in m else "offline"


def _parse_slot_start_datetime(slot_date_str, time_slot_str):
    try:
        start_part = time_slot_str.split("–")[0].split("-")[0].strip()
        dt = datetime.strptime(f"{slot_date_str} {start_part}", "%Y-%m-%d %I:%M %p")
        return dt.replace(tzinfo=IST)
    except Exception:
        return None


def clean_expired_reservations():
    if not is_postgres():
        with _SQLITE_LOCK:
            return _clean_expired_reservations_impl()
    return _clean_expired_reservations_impl()


def _clean_expired_reservations_impl():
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


def seed_slots_for_date_mode(cursor, slot_date, mode):
    norm_mode = normalize_slot_mode(mode)
    cfg = get_schedule_config()
    slots_list = cfg["online_slots"] if norm_mode == "online" else cfg["offline_slots"]
    enabled_days = cfg["online_days"] if norm_mode == "online" else cfg["offline_days"]

    try:
        weekday = datetime.strptime(slot_date, "%Y-%m-%d").weekday()
        day_enabled = 1 if weekday in enabled_days else 0
    except Exception:
        day_enabled = 1

    pg_mode = is_postgres()
    sql_ins = _insert_ignore_sql(
        "doctor_slots",
        ("id", "slot_date", "mode", "time_slot", "is_available", "booked_appointment_id"),
        pg_mode
    )
    for s in slots_list:
        slot_id = f"SLOT_{slot_date}_{norm_mode}_{s.replace(' ', '_').replace(':', '').replace('–', '-')}"
        cursor.execute(sql_ins, (slot_id, slot_date, norm_mode, s, day_enabled, None))


def reserve_slot(slot_date, mode, time_slot, appointment_id, session_token=None, duration_seconds=900):
    if not is_postgres():
        with _SQLITE_LOCK:
            return _reserve_slot_impl(slot_date, mode, time_slot, appointment_id, session_token=session_token, duration_seconds=duration_seconds)
    return _reserve_slot_impl(slot_date, mode, time_slot, appointment_id, session_token=session_token, duration_seconds=duration_seconds)


def _reserve_slot_impl(slot_date, mode, time_slot, appointment_id, session_token=None, duration_seconds=900):
    clean_expired_reservations()
    norm_mode = normalize_slot_mode(mode)

    # Reject past dates
    today_str = today_ist_str()
    if slot_date < today_str:
        return {"success": False, "error": "Cannot book appointments in the past. Please choose today or a future date."}

    # Reject past time slots on today's date
    if slot_date == today_str:
        slot_dt = _parse_slot_start_datetime(slot_date, time_slot)
        if slot_dt and slot_dt <= now_ist():
            return {"success": False, "error": "This time slot has already passed for today. Please choose an upcoming time slot."}

    # Check blocked dates
    blocked_reason = is_date_blocked(slot_date, norm_mode)
    if blocked_reason is not None:
        return {"success": False, "error": f"Dr. Apkesha Patel is unavailable on {slot_date}. Please choose another date."}

    cfg = get_schedule_config()
    capacity = cfg.get("slot_capacity", 1)

    pg_mode = is_postgres()
    conn = get_db()
    if not pg_mode:
        conn._conn.isolation_level = None
        conn._conn.execute("BEGIN IMMEDIATE")
    committed = False
    try:
        cursor = conn.cursor()
        seed_slots_for_date_mode(cursor, slot_date, norm_mode)

        cursor.execute("""
            SELECT booked_appointment_id, is_available 
            FROM doctor_slots 
            WHERE slot_date = ? AND mode = ? AND time_slot = ?
        """, (slot_date, norm_mode, time_slot))
        row = cursor.fetchone()
        if row:
            if not row["is_available"]:
                return {"success": False, "error": "This slot is currently unavailable. Please select another slot."}
            if capacity == 1 and row["booked_appointment_id"] and row["booked_appointment_id"] != appointment_id:
                return {"success": False, "error": "This slot is already booked for another patient."}

        # Check active confirmed/awaiting appointments for the SAME date, time_slot, and mode
        cursor.execute("""
            SELECT id, consultation_mode FROM appointments
            WHERE appointment_date = ? AND time_slot = ? AND status IN ('Confirmed', 'CONFIRMED', 'AWAITING_DOCTOR_APPROVAL') AND id != ?
        """, (slot_date, time_slot, appointment_id))
        same_mode_booked = [r for r in cursor.fetchall() if normalize_slot_mode(r["consultation_mode"]) == norm_mode]
        if len(same_mode_booked) >= capacity:
            return {"success": False, "error": "This slot is already booked. Please choose an alternate time slot."}

        now = time.time()
        cursor.execute("""
            DELETE FROM slot_reservations
            WHERE slot_date = ? AND mode = ? AND time_slot = ? AND expires_at <= ?
        """, (slot_date, norm_mode, time_slot, now))

        # Check active temporary reservation for a different appointment
        cursor.execute("""
            SELECT appointment_id, expires_at FROM slot_reservations
            WHERE slot_date = ? AND mode = ? AND time_slot = ? AND expires_at > ?
        """, (slot_date, norm_mode, time_slot, now))
        active_res = cursor.fetchone()
        if active_res and active_res["appointment_id"] != appointment_id and (len(same_mode_booked) + 1 >= capacity):
            return {"success": False, "error": "This slot is temporarily reserved by another patient completing payment. Please select another slot."}

        res_id = f"RES-{secrets.token_hex(6).upper()}"
        expires_at = now + duration_seconds
        if active_res and active_res["appointment_id"] == appointment_id:
            cursor.execute("""
                UPDATE slot_reservations
                SET id = ?, session_token = ?, expires_at = ?, created_at = ?
                WHERE slot_date = ? AND mode = ? AND time_slot = ? AND appointment_id = ?
            """, (res_id, session_token, expires_at, now, slot_date, norm_mode, time_slot, appointment_id))
        else:
            ins_sql = _insert_ignore_sql(
                "slot_reservations",
                ("id", "slot_date", "mode", "time_slot", "appointment_id", "session_token", "expires_at", "created_at"),
                pg_mode
            )
            cursor.execute(ins_sql, (res_id, slot_date, norm_mode, time_slot, appointment_id, session_token, expires_at, now))

        cursor.execute("""
            SELECT appointment_id, expires_at FROM slot_reservations
            WHERE slot_date = ? AND mode = ? AND time_slot = ? AND expires_at > ?
        """, (slot_date, norm_mode, time_slot, now))
        winner = cursor.fetchone()
        if not winner or winner["appointment_id"] != appointment_id:
            return {"success": False, "error": "This slot is temporarily reserved by another patient completing payment. Please select another slot."}

        conn.commit()
        committed = True
        return {"success": True, "reservation_id": res_id, "expires_at": expires_at}
    finally:
        if not committed:
            try:
                conn.rollback()
            except Exception:
                pass
        conn.close()


def release_slot_reservation(appointment_id):
    if not appointment_id:
        return
    if not is_postgres():
        with _SQLITE_LOCK:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM slot_reservations WHERE appointment_id = ?", (appointment_id,))
            conn.commit()
            conn.close()
        return
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM slot_reservations WHERE appointment_id = ?", (appointment_id,))
    conn.commit()
    conn.close()


def confirm_slot_booking(slot_date, mode, time_slot, appointment_id):
    if not is_postgres():
        with _SQLITE_LOCK:
            release_slot_reservation(appointment_id)
            return book_slot(slot_date, mode, time_slot, appointment_id)
    release_slot_reservation(appointment_id)
    return book_slot(slot_date, mode, time_slot, appointment_id)


def get_slots_for_date(slot_date, mode):
    clean_expired_reservations()
    norm_mode = normalize_slot_mode(mode)
    cfg = get_schedule_config()
    capacity = cfg.get("slot_capacity", 1)
    configured_order = cfg["online_slots"] if norm_mode == "online" else cfg["offline_slots"]
    blocked_reason = is_date_blocked(slot_date, norm_mode)

    conn = get_db()
    cursor = conn.cursor()
    seed_slots_for_date_mode(cursor, slot_date, norm_mode)
    conn.commit()

    cursor.execute("""
        SELECT ds.*, a.patient_name, a.status as appointment_status, a.phone as patient_phone
        FROM doctor_slots ds
        LEFT JOIN appointments a ON ds.booked_appointment_id = a.id
        WHERE ds.slot_date = ? AND ds.mode = ?
    """, (slot_date, norm_mode))
    rows = cursor.fetchall()

    # Active confirmed appointments filtered by normalized mode
    active_apps_by_slot = {}
    cursor.execute("""
        SELECT id, patient_name, phone, time_slot, status, consultation_mode
        FROM appointments
        WHERE appointment_date = ? AND status IN ('Confirmed', 'CONFIRMED', 'AWAITING_DOCTOR_APPROVAL')
    """, (slot_date,))
    for a in cursor.fetchall():
        if normalize_slot_mode(a["consultation_mode"]) == norm_mode:
            active_apps_by_slot.setdefault(a["time_slot"], []).append(a)

    now = time.time()
    active_reservations = {}
    cursor.execute("""
        SELECT time_slot, appointment_id FROM slot_reservations
        WHERE slot_date = ? AND mode = ? AND expires_at > ?
    """, (slot_date, norm_mode, now))
    for r in cursor.fetchall():
        active_reservations[r["time_slot"]] = r["appointment_id"]

    conn.close()

    # Order slots consistently according to configured order
    order_index = {ts: idx for idx, ts in enumerate(configured_order)}
    rows.sort(key=lambda r: order_index.get(r["time_slot"], 999))

    today_str = today_ist_str()
    now_dt = now_ist()

    result = []
    for r in rows:
        ts = r["time_slot"]
        slot_apps = active_apps_by_slot.get(ts, [])
        reserved_by = active_reservations.get(ts)

        booked_count = len(slot_apps)
        if r["booked_appointment_id"] and not any(a["id"] == r["booked_appointment_id"] for a in slot_apps):
            booked_count += 1

        is_past = False
        if slot_date < today_str:
            is_past = True
        elif slot_date == today_str:
            slot_dt = _parse_slot_start_datetime(slot_date, ts)
            if slot_dt and slot_dt <= now_dt:
                is_past = True

        is_booked = booked_count >= capacity or bool(reserved_by)
        is_avail = bool(r["is_available"]) and (blocked_reason is None) and not is_past and not bool(reserved_by)

        first_app = slot_apps[0] if slot_apps else None
        app_id = r["booked_appointment_id"] or (first_app["id"] if first_app else reserved_by)
        p_name = r["patient_name"] or (first_app["patient_name"] if first_app else ("Reserved (Payment in progress)" if reserved_by else None))

        result.append({
            "id": r["id"],
            "slot_date": r["slot_date"],
            "mode": r["mode"],
            "time_slot": ts,
            "is_available": is_avail,
            "is_booked": is_booked,
            "is_past": is_past,
            "is_blocked_date": blocked_reason is not None,
            "is_reserved": bool(reserved_by),
            "booked_count": booked_count,
            "capacity": capacity,
            "booked_appointment_id": app_id,
            "patient_name": p_name
        })

    return result


def get_week_schedule(start_date_str=None):
    if start_date_str:
        try:
            start_dt = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        except Exception:
            start_dt = now_ist().date()
    else:
        start_dt = now_ist().date()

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
            "is_today": (cur_date == now_ist().date()),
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
    cursor.execute("UPDATE doctor_slots SET booked_appointment_id = NULL WHERE booked_appointment_id = ?", (appointment_id,))
    conn.commit()
    conn.close()


# ============================================================
# RAZORPAY PAYMENT, WEBHOOK & NOTIFICATION LOGS
# ============================================================
def record_razorpay_order(appointment_id, order_id, amount, currency="INR"):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE appointments
        SET order_id = ?, status = 'Pending Payment', payment_status = 'Created', updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (order_id, appointment_id))

    pay_id = f"PAY-ORD-{order_id.replace('order_', '')}"
    cursor.execute("""
        INSERT INTO payments (id, appointment_id, amount, currency, payment_method, provider, status, order_id)
        VALUES (?, ?, ?, ?, 'razorpay', 'Razorpay', 'Created', ?)
        ON CONFLICT(id) DO UPDATE SET order_id = excluded.order_id, status = 'Created'
    """, (pay_id, appointment_id, float(amount), currency, order_id))

    conn.commit()
    conn.close()


def get_payment_owner_appointment(payment_id):
    if not payment_id:
        return None
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT appointment_id FROM payments WHERE payment_id = ? AND status = 'SUCCESS' LIMIT 1", (payment_id,))
    row = cursor.fetchone()
    conn.close()
    return row["appointment_id"] if row else None


def is_payment_already_recorded(appointment_id, payment_id=None, order_id=None):
    conn = get_db()
    cursor = conn.cursor()
    if payment_id:
        cursor.execute(
            "SELECT id FROM payments WHERE appointment_id = ? AND payment_id = ? AND status = 'SUCCESS'",
            (appointment_id, payment_id)
        )
        if cursor.fetchone():
            conn.close()
            return True
    cursor.execute("SELECT status, payment_status, razorpay_payment_id FROM appointments WHERE id = ?", (appointment_id,))
    row = cursor.fetchone()
    conn.close()
    if row and (row["status"] or "").lower() in ("confirmed", "completed") and (row["payment_status"] or "").lower() in ("paid", "successful", "success"):
        return True
    return False


def record_razorpay_success(appointment_id, order_id, payment_id, signature, payment_method="razorpay", payer_details=None):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appointments WHERE id = ?", (appointment_id,))
    app = cursor.fetchone()
    if not app:
        conn.close()
        return None

    # Idempotency: prevent duplicate payment capture
    if (app["status"] or "").lower() == "confirmed" and (app["payment_status"] or "").lower() in ("paid", "successful", "success") and app["razorpay_payment_id"] == payment_id:
        conn.close()
        return get_appointment(appointment_id)

    now_ts = time.time()
    receipt_no = f"RCP-{now_ist().strftime('%Y%m')}-{appointment_id.replace('AP-', '')}"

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

    cursor.execute(
        "SELECT id FROM payments WHERE appointment_id = ? AND (order_id = ? OR payment_id = ?)",
        (appointment_id, order_id, payment_id)
    )
    existing_pay = cursor.fetchone()
    pay_db_id = existing_pay["id"] if existing_pay else f"PAY-{now_ist().strftime('%y%m%d')}-{payment_id[-8:]}"

    cursor.execute("""
        INSERT INTO payments (
            id, appointment_id, amount, currency, payment_method, provider,
            status, transaction_ref, order_id, payment_id, signature,
            payer_details, receipt_number, verified_at
        ) VALUES (?, ?, ?, 'INR', ?, 'Razorpay', 'SUCCESS', ?, ?, ?, ?, ?, ?, ?)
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

    confirm_slot_booking(app["appointment_date"], app["consultation_mode"], app["time_slot"], appointment_id)
    return get_appointment(appointment_id)


def record_razorpay_failure(appointment_id, order_id=None, error_code=None, error_desc=None, cancelled=False):
    conn = get_db()
    cursor = conn.cursor()

    new_status = "Payment Cancelled" if cancelled else "Payment Failed"
    new_pay_status = "Cancelled" if cancelled else "Failed"
    pay_row_status = "CANCELLED" if cancelled else "FAILED"

    cursor.execute("""
        UPDATE appointments
        SET status = ?, payment_status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND status NOT IN ('Confirmed', 'CONFIRMED', 'Completed')
    """, (new_status, new_pay_status, appointment_id))

    if order_id:
        cursor.execute("""
            UPDATE payments
            SET status = ?, error_code = ?, error_description = ?
            WHERE appointment_id = ? AND order_id = ? AND status != 'SUCCESS'
        """, (pay_row_status, error_code, error_desc, appointment_id, order_id))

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
    pg_mode = is_postgres()
    conn = get_db()
    cursor = conn.cursor()
    wid = f"WHE-{int(time.time() * 1000) % 10000000:07d}"
    sql = _insert_ignore_sql(
        "webhook_events",
        ("id", "event_id", "event_type", "payload", "status", "processed_at"),
        pg_mode
    )
    cursor.execute(sql, (
        wid,
        str(event_id).strip(),
        str(event_type).strip(),
        json.dumps(payload) if isinstance(payload, (dict, list)) else str(payload),
        status,
        time.time()
    ))
    conn.commit()
    conn.close()


def is_email_already_sent(appointment_id, email_type):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id FROM email_logs WHERE appointment_id = ? AND email_type = ? AND status = 'SENT'",
        (appointment_id, email_type)
    )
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


def get_email_logs(appointment_id=None, limit=50):
    conn = get_db()
    cursor = conn.cursor()
    if appointment_id:
        cursor.execute(
            "SELECT * FROM email_logs WHERE appointment_id = ? ORDER BY id DESC LIMIT ?",
            (appointment_id, int(limit))
        )
    else:
        cursor.execute(
            "SELECT * FROM email_logs ORDER BY id DESC LIMIT ?",
            (int(limit),)
        )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def create_testimonial(patient_name, phone, consultation_type, health_focus, rating, message, consent_given=True, status="APPROVED", show_name=False):
    pg_mode = is_postgres()
    conn = get_db()
    cursor = conn.cursor()
    rating_val = int(rating) if rating is not None else None
    consent_val = 1 if consent_given else 0
    show_name_val = 1 if show_name else 0
    clean_status = str(status or "APPROVED").strip().upper()
    if clean_status not in ("PENDING", "APPROVED", "REJECTED"):
        clean_status = "APPROVED"
    approved_ts = now_ist().strftime("%Y-%m-%d %H:%M:%S") if clean_status == "APPROVED" else None
    if pg_mode:
        cursor.execute(
            """
            INSERT INTO testimonials (patient_name, phone, consultation_type, health_focus, rating, message, consent_given, show_name, status, approved_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id
            """,
            (patient_name.strip(), (phone or "").strip(), consultation_type.strip(), health_focus.strip(), rating_val, message.strip(), consent_val, show_name_val, clean_status, approved_ts)
        )
        tid = cursor.fetchone()["id"]
    else:
        cursor.execute(
            """
            INSERT INTO testimonials (patient_name, phone, consultation_type, health_focus, rating, message, consent_given, show_name, status, approved_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (patient_name.strip(), (phone or "").strip(), consultation_type.strip(), health_focus.strip(), rating_val, message.strip(), consent_val, show_name_val, clean_status, approved_ts)
        )
        tid = cursor.lastrowid
    conn.commit()
    conn.close()
    return tid


def get_approved_testimonials(limit=12):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id,
               CASE WHEN COALESCE(show_name, 0) = 1 THEN patient_name ELSE NULL END AS display_name,
               COALESCE(show_name, 0) AS show_name,
               consultation_type, health_focus, rating, message, approved_at, created_at
        FROM testimonials
        WHERE status = 'APPROVED' AND consent_given = 1
        ORDER BY COALESCE(approved_at, CAST(created_at AS TEXT)) DESC, id DESC
        LIMIT ?
        """,
        (int(limit),)
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def get_all_testimonials(limit=200):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM testimonials ORDER BY CASE WHEN status = 'PENDING' THEN 0 ELSE 1 END, id DESC LIMIT ?",
        (int(limit),)
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def update_testimonial_status(testimonial_id, new_status):
    clean_status = str(new_status).strip().upper()
    if clean_status not in ("PENDING", "APPROVED", "REJECTED"):
        return None
    conn = get_db()
    cursor = conn.cursor()
    approved_ts = now_ist().strftime("%Y-%m-%d %H:%M:%S") if clean_status == "APPROVED" else None
    cursor.execute(
        "UPDATE testimonials SET status = ?, approved_at = ? WHERE id = ?",
        (clean_status, approved_ts, int(testimonial_id))
    )
    conn.commit()
    cursor.execute("SELECT * FROM testimonials WHERE id = ?", (int(testimonial_id),))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def delete_testimonial(testimonial_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM testimonials WHERE id = ?", (int(testimonial_id),))
    existing = cursor.fetchone()
    if not existing:
        conn.close()
        return False
    cursor.execute("DELETE FROM testimonials WHERE id = ?", (int(testimonial_id),))
    conn.commit()
    conn.close()
    return True


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully:", get_storage_info())
    print("Stats:", get_stats())
