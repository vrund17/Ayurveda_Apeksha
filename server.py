"""
Dr. Apkesha Patel | Ayurvedic Healthcare Brand & Clinical Consultation Backend
Built with Python Flask + Dual SQLite/PostgreSQL persistence.
"""

import os
import json
import time
import re
import hmac
import hashlib
import html
import secrets

# Python 3.8 OpenSSL compatibility patch for ReportLab
_orig_hashlib_md5 = hashlib.md5
def _safe_hashlib_md5(*args, **kwargs):
    kwargs.pop("usedforsecurity", None)
    return _orig_hashlib_md5(*args, **kwargs)
hashlib.md5 = _safe_hashlib_md5

import smtplib
from io import BytesIO
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import parseaddr
import urllib.parse
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, send_from_directory, make_response, render_template_string, redirect

import razorpay
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

import database as db

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_local_dotenv():
    if os.environ.get("AYURVEDA_SKIP_DOTENV") == "1":
        return
    env_path = os.path.join(BASE_DIR, ".env")
    if not os.path.isfile(env_path):
        return
    try:
        with open(env_path, "r", encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and k not in os.environ:
                    os.environ[k] = v
    except Exception:
        pass


_load_local_dotenv()

app = Flask(__name__, static_folder=None)
app.config["JSON_SORT_KEYS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(32).hex()
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

_db_initialized = False
_last_init_error = None


def ensure_db_initialized():
    global _db_initialized, _last_init_error
    if _db_initialized:
        return True
    try:
        db.init_db()
        _db_initialized = True
        _last_init_error = None
        return True
    except Exception as _init_err:
        import traceback
        tb_list = traceback.extract_tb(_init_err.__traceback__)
        loc = f"{os.path.basename(tb_list[-1].filename)}:{tb_list[-1].lineno}({tb_list[-1].name})" if tb_list else ""
        _last_init_error = f"{type(_init_err).__name__}@{loc}: {str(_init_err)[:140]}"
        print(f"[WARN] Database init deferred: {_last_init_error}")
        return False


ensure_db_initialized()


@app.before_request
def _ensure_ready():
    if request.path.startswith("/api/") and request.path != "/api/health" and not _db_initialized:
        ensure_db_initialized()

# ============================================================
# CYBER SECURITY HARDENING & DEFENSE IN DEPTH
# ============================================================
ALLOWED_STATIC_EXTENSIONS = {
    ".html", ".htm", ".css", ".js", ".json", ".txt", ".xml",
    ".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".ico",
    ".woff", ".woff2", ".ttf", ".eot", ".otf", ".pdf"
}

BLOCKED_SENSITIVE_PATTERNS = {
    ".py", ".pyc", ".pyd", ".db", ".sqlite", ".sqlite3",
    ".env", ".git", ".github", ".yml", ".yaml", ".ini",
    ".cfg", ".conf", ".sh", ".bat", ".ps1", ".md", ".log", ".bak", ".sql"
}


class SecurityRateLimiter:
    """In-memory rate limiter for brute-force & spam protection."""

    def __init__(self):
        self.login_attempts = {}
        self.endpoint_counts = {}

    def check_login_rate(self, ip, max_attempts=7, window_seconds=900):
        now = time.time()
        attempts = [t for t in self.login_attempts.get(ip, []) if now - t < window_seconds]
        self.login_attempts[ip] = attempts
        return len(attempts) < max_attempts

    def record_failed_login(self, ip):
        now = time.time()
        self.login_attempts.setdefault(ip, []).append(now)

    def reset_login(self, ip):
        self.login_attempts.pop(ip, None)

    def check_rate(self, ip, endpoint, max_requests=30, window_seconds=60):
        now = time.time()
        key = f"{ip}:{endpoint}"
        reqs = [t for t in self.endpoint_counts.get(key, []) if now - t < window_seconds]
        if len(reqs) >= max_requests:
            return False
        reqs.append(now)
        self.endpoint_counts[key] = reqs
        return True


security_limiter = SecurityRateLimiter()


def sanitize_text(val, max_length=1000):
    if val is None:
        return ""
    s = str(val).strip()
    s = re.sub(r'<\s*script[^>]*>.*?<\s*/\s*script\s*>', '', s, flags=re.IGNORECASE | re.DOTALL)
    s = re.sub(r'<\s*iframe[^>]*>.*?<\s*/\s*iframe\s*>', '', s, flags=re.IGNORECASE | re.DOTALL)
    s = re.sub(r'<\s*style[^>]*>.*?<\s*/\s*style\s*>', '', s, flags=re.IGNORECASE | re.DOTALL)
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'javascript:', '', s, flags=re.IGNORECASE)
    return s[:max_length]


def validate_indian_phone(phone):
    digits = "".join(c for c in str(phone or "") if c.isdigit())
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) != 10:
        return None
    if digits[0] not in ("6", "7", "8", "9"):
        return None
    if len(set(digits)) == 1:
        return None
    return digits


def validate_email(email):
    if not email:
        return True
    return bool(re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]{2,}$', str(email).strip()))


BANNED_FEEDBACK_TERMS = (
    # English profanity & abuse
    "fuck", "fucking", "fucker", "fucked", "shit", "bullshit", "bitch",
    "asshole", "bastard", "cunt", "dick", "pussy", "whore", "slut",
    "motherfucker", "dumbass", "idiot", "moron",
    # Hindi / Hinglish & Gujarati abusive terms
    "madarchod", "bhenchod", "behenchod", "bhosdike", "bhosdi",
    "chutiya", "chutiye", "gandu", "gaand", "harami", "haramkhor",
    "kamina", "kamine", "randi", "chinal", "loda", "lauda", "lodo",
    "bhadvo", "chodu", "ભડવો", "માદરચોદ", "ચૂતિયા", "રાંડ",
    "मादरचोद", "बहनचोद", "चूतिया", "भोसड़ी", "हरामी", "रंडी",
    # Spam, explicit & defamatory abuse
    "porn", "xxx", "escort", "viagra", "casino", "betting", "crypto", "bitcoin",
)

_URL_SPAM_RE = re.compile(r'(https?://|www\.|t\.me/|\.[a-z]{2,4}/)', re.IGNORECASE)


def contains_banned_feedback_words(text):
    """Return True if text contains profanity, abusive slurs, or spam URLs (word-boundary safe)."""
    raw = str(text or "").strip()
    if not raw:
        return False
    if _URL_SPAM_RE.search(raw):
        return True

    # Normalize common obfuscation (e.g. f*ck -> fuck, sh!t -> shit) for compact tokens
    lowered = raw.lower()
    deobfuscated = (
        lowered
        .replace("@", "a")
        .replace("$", "s")
        .replace("!", "i")
        .replace("0", "o")
        .replace("1", "i")
        .replace("3", "e")
    )
    extra_env = [w.strip().lower() for w in os.environ.get("BANNED_FEEDBACK_WORDS", "").split(",") if w.strip()]
    terms = BANNED_FEEDBACK_TERMS + tuple(extra_env)

    for candidate in (lowered, deobfuscated):
        # Also test collapsed punctuation inside tokens (e.g., f*u*c*k or f.u.c.k)
        collapsed = re.sub(r'([A-Za-z])[\*_\.\-]+(?=[A-Za-z])', r'\1', candidate)
        for sample in (candidate, collapsed):
            for term in terms:
                if not term:
                    continue
                if term.isascii():
                    pattern = r'(?<![a-z0-9])' + re.escape(term) + r'(?![a-z0-9])'
                    if re.search(pattern, sample):
                        return True
                elif term in sample:
                    return True
    return False


def get_client_ip():
    # Prefer trusted edge/proxy headers (Vercel sets X-Vercel-Forwarded-For / X-Real-IP)
    # rather than trusting client-spoofable leftmost X-Forwarded-For values.
    vercel_ip = (request.headers.get("X-Vercel-Forwarded-For") or "").split(",")[0].strip()
    if vercel_ip:
        return vercel_ip
    real_ip = (request.headers.get("X-Real-IP") or "").strip()
    if real_ip:
        return real_ip
    xff = request.headers.get("X-Forwarded-For")
    if xff:
        return xff.split(",")[-1].strip()
    return request.remote_addr or "127.0.0.1"


def get_auth_token():
    auth_hdr = request.headers.get("Authorization", "")
    if auth_hdr.startswith("Bearer "):
        return auth_hdr[7:].strip()
    if request.headers.get("X-Doctor-Token"):
        return request.headers.get("X-Doctor-Token").strip()
    if request.cookies.get("doc_auth_token"):
        return request.cookies.get("doc_auth_token").strip()
    return None


def is_doctor_authenticated():
    token = get_auth_token()
    if not token:
        return False
    return db.verify_doctor_session(token)


def get_public_base_url():
    env_url = (os.environ.get("PUBLIC_BASE_URL") or "").strip().rstrip("/")
    if env_url:
        return env_url
    return "https://ayurvedaapeksha.vercel.app"


def _is_allowed_cors_origin(origin):
    if not origin:
        return False
    try:
        parsed = urllib.parse.urlparse(origin)
        host = (parsed.hostname or "").lower()
    except Exception:
        return False
    allowed_hosts = {
        "ayurvedaapeksha.vercel.app",
        "localhost",
        "127.0.0.1",
    }
    pub_host = urllib.parse.urlparse(get_public_base_url()).hostname
    if pub_host:
        allowed_hosts.add(pub_host.lower())
    return host in allowed_hosts


# ============================================================
# CORS & HARDENED SECURITY HEADERS
# ============================================================
@app.after_request
def add_headers(response):
    origin = request.headers.get("Origin", "")
    if origin and _is_allowed_cors_origin(origin):
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Credentials"] = "true"
        response.headers["Vary"] = "Origin"
    else:
        response.headers["Access-Control-Allow-Origin"] = get_public_base_url()
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization, X-Doctor-Token, X-Requested-With, Accept, Origin"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains; preload"
    response.headers["Permissions-Policy"] = 'camera=(), microphone=(), geolocation=(), payment=(self "https://checkout.razorpay.com")'
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com https://unpkg.com https://checkout.razorpay.com https://cdn.razorpay.com; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src 'self' https://fonts.gstatic.com; "
        "img-src 'self' data: https:; "
        "connect-src 'self' https://unpkg.com https://api.razorpay.com https://checkout.razorpay.com https://cdn.razorpay.com https://lumberjack.razorpay.com https://wa.me; "
        "frame-src 'self' https://api.razorpay.com https://checkout.razorpay.com; "
        "frame-ancestors 'self'; "
        "form-action 'self'; "
        "object-src 'none'; "
        "base-uri 'self';"
    )
    if request.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    elif any(request.path.endswith(ext) for ext in (".css", ".js")):
        response.headers["Cache-Control"] = "public, max-age=0, must-revalidate"
    elif any(request.path.endswith(ext) for ext in (".jpg", ".jpeg", ".png", ".webp", ".svg")):
        response.headers["Cache-Control"] = "public, max-age=3600"
    return response


@app.route("/api/<path:subpath>", methods=["OPTIONS"])
def handle_options(subpath):
    return "", 204


# ============================================================
# STATIC FILES & WEB PAGES SERVING
# ============================================================
@app.route("/")
def serve_index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/admin")
@app.route("/admin/")
def serve_admin():
    return send_from_directory(BASE_DIR, "admin.html")


@app.route("/doctor")
@app.route("/doctor/")
def serve_doctor():
    return redirect("/admin", code=301)


@app.route("/<path:filename>")
def serve_static(filename):
    if ".." in filename or filename.startswith(("/", "\\")):
        return jsonify({"error": "Forbidden: Path traversal blocked"}), 403

    safe_path = os.path.abspath(os.path.join(BASE_DIR, filename))
    try:
        if os.path.commonpath([BASE_DIR, safe_path]) != BASE_DIR:
            return jsonify({"error": "Forbidden: Path traversal blocked"}), 403
    except ValueError:
        return jsonify({"error": "Forbidden: Path traversal blocked"}), 403

    segments = filename.replace("\\", "/").split("/")
    for seg in segments:
        if seg.startswith(".") and seg not in (".", ".."):
            return jsonify({"error": "Forbidden: Sensitive file access blocked"}), 403

    _, ext = os.path.splitext(filename.lower())
    if ext in BLOCKED_SENSITIVE_PATTERNS:
        return jsonify({"error": "Forbidden: Access restricted"}), 403

    if os.path.isfile(safe_path):
        if ext not in ALLOWED_STATIC_EXTENSIONS:
            return jsonify({"error": "Forbidden: File type access not permitted"}), 403
        if ext == ".html":
            lower_name = filename.lower().lstrip("/")
            if lower_name == "index.html":
                target = "/"
            elif lower_name == "doctor.html":
                target = "/admin"
            else:
                target = "/" + filename[:-5].lstrip("/")
            qs = request.query_string.decode("utf-8", errors="ignore")
            if qs:
                target = f"{target}?{qs}"
            return redirect(target, code=301)
        return send_from_directory(BASE_DIR, filename)
    elif os.path.isfile(safe_path + ".html"):
        return send_from_directory(BASE_DIR, filename + ".html")
    else:
        return jsonify({"error": "Page not found", "path": filename}), 404


# ============================================================
# RAZORPAY CONFIGURATION HELPERS
# ============================================================
def get_razorpay_credentials():
    env_id = (os.environ.get("RAZORPAY_KEY_ID") or "").strip()
    env_secret = (os.environ.get("RAZORPAY_KEY_SECRET") or "").strip()
    if env_id and env_secret and env_id not in db.PLACEHOLDER_PAYMENT_VALUES and env_secret not in db.PLACEHOLDER_PAYMENT_VALUES:
        return env_id, env_secret, "env"

    settings = db.get_settings()
    db_id = (settings.get("razorpay_key_id") or "").strip()
    db_secret = (settings.get("razorpay_key_secret") or "").strip()
    if db_id and db_secret and db_id not in db.PLACEHOLDER_PAYMENT_VALUES and db_secret not in db.PLACEHOLDER_PAYMENT_VALUES:
        return db_id, db_secret, "settings"

    return "", "", "unconfigured"


def get_razorpay_client():
    key_id, key_secret, source = get_razorpay_credentials()
    if not key_id or not key_secret:
        return None, "", ""
    try:
        return razorpay.Client(auth=(key_id, key_secret)), key_id, key_secret
    except Exception:
        return None, "", ""


def is_smtp_configured():
    return bool(
        (os.environ.get("SMTP_HOST") or "").strip()
        and (os.environ.get("SMTP_USER") or "").strip()
        and (os.environ.get("SMTP_PASSWORD") or "").strip()
    )


# ============================================================
# API: HEALTH & SYSTEM STATUS
# ============================================================
@app.route("/api/health", methods=["GET"])
def api_health():
    diag = db.get_env_diagnostics()
    storage = db.get_storage_info()
    init_ok = ensure_db_initialized()

    settings = {}
    has_admin = False
    try:
        if init_ok:
            settings = db.get_settings()
            has_admin = db.has_doctor_users()
    except Exception as exc:
        if not _last_init_error:
            _set_err = type(exc).__name__
        else:
            _set_err = _last_init_error
    else:
        _set_err = _last_init_error

    key_id, key_secret, _ = ("", "", "unconfigured")
    try:
        key_id, key_secret, _ = get_razorpay_credentials() if init_ok else (
            (os.environ.get("RAZORPAY_KEY_ID") or "").strip(),
            (os.environ.get("RAZORPAY_KEY_SECRET") or "").strip(),
            "env"
        )
    except Exception:
        pass

    health_payload = {
        "status": "ok" if init_ok else "degraded",
        "database": storage["backend"],
        "database_persistent": storage["persistent"],
        "razorpay_configured": bool(key_id and key_secret and key_id not in db.PLACEHOLDER_PAYMENT_VALUES),
        "smtp_configured": is_smtp_configured(),
        "admin_configured": has_admin,
        "payment_policy": settings.get("payment_policy", "required_all")
    }
    if is_doctor_authenticated():
        health_payload.update({
            "database_env_present": diag["database_env_present"],
            "database_url_valid": diag["database_url_valid"],
            "database_placeholder_detected": diag["database_placeholder_detected"],
            "supabase_direct_ipv6_host": diag["supabase_direct_ipv6_host"],
            "admin_env_present": diag["admin_env_present"],
            "admin_rejected_weak_default": diag["admin_rejected_weak_default"],
            "init_error": _set_err,
        })
    return jsonify(health_payload)


@app.route("/api/admin/system-status", methods=["GET"])
def api_admin_system_status():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    key_id, key_secret, source = get_razorpay_credentials()
    storage = db.get_storage_info()
    webhook_secret = (os.environ.get("RAZORPAY_WEBHOOK_SECRET") or "").strip()
    return jsonify({
        "success": True,
        "system": {
            "database_backend": storage["backend"],
            "database_persistent": storage["persistent"],
            "razorpay_configured": bool(key_id and key_secret),
            "razorpay_mode": ("live" if key_id.startswith("rzp_live_") else ("test" if key_id.startswith("rzp_test_") else "unconfigured")),
            "razorpay_source": source,
            "webhook_configured": bool(webhook_secret and not webhook_secret.startswith("whsec_your_")),
            "smtp_configured": is_smtp_configured()
        }
    })


# ============================================================
# API: DOCTOR & CLINIC INFORMATION
# ============================================================
@app.route("/api/doctor-info", methods=["GET", "POST"])
def api_doctor_info():
    if request.method == "POST":
        if not is_doctor_authenticated():
            return jsonify({"success": False, "error": "Doctor authentication required to modify clinical settings"}), 401
        data = request.get_json(silent=True) or {}
        allowed_keys = {
            "doctor_name", "phone", "whatsapp", "email",
            "online_fee", "in_clinic_fee", "clinic_address",
            "upi_id", "upi_payee_name", "payment_policy",
            "razorpay_key_id", "razorpay_key_secret"
        }
        clean = {}
        for k, v in data.items():
            if k not in allowed_keys:
                continue
            if k in ("online_fee", "in_clinic_fee"):
                try:
                    num = float(v)
                    if num < 0 or num > 100000:
                        return jsonify({"success": False, "error": f"Invalid fee value for {k}"}), 400
                    clean[k] = str(int(num) if num.is_integer() else num)
                except Exception:
                    return jsonify({"success": False, "error": f"Invalid numeric fee for {k}"}), 400
            elif k == "payment_policy":
                if v in ("required_all", "online_required_clinic_optional", "request_only"):
                    clean[k] = v
            elif k in ("razorpay_key_id", "razorpay_key_secret"):
                val = str(v or "").strip()
                if val and not val.startswith("••") and val not in db.PLACEHOLDER_PAYMENT_VALUES:
                    clean[k] = val
            else:
                clean[k] = sanitize_text(v, 300)

        if clean:
            db.update_settings(clean)
        updated = db.get_settings()
        if "razorpay_key_secret" in updated:
            updated["razorpay_key_secret"] = "••••••••••••" if updated["razorpay_key_secret"] else ""
        return jsonify({"success": True, "settings": updated})

    settings = db.get_settings()
    cfg = db.get_schedule_config()
    key_id, key_secret, _ = get_razorpay_credentials()

    public_doctor = {
        "doctor_name": settings.get("doctor_name", "Dr. Apkesha Patel"),
        "degree": settings.get("degree", "BAMS – Bachelor of Ayurvedic Medicine and Surgery"),
        "title": settings.get("title", "Ayurvedic Physician | AYUSH Medical Officer (Govt. Primary Health Centre, Gujarat)"),
        "experience": settings.get("experience", "4+ Years of Professional Healthcare Experience"),
        "phone": settings.get("phone", "+91 83476 75394"),
        "whatsapp": settings.get("whatsapp", "918347675394"),
        "email": settings.get("email", "apexapatel316@gmail.com"),
        "online_fee": settings.get("online_fee", "600"),
        "in_clinic_fee": settings.get("in_clinic_fee", "500"),
        "clinic_address": settings.get("clinic_address", "Lunawada, Mahisagar, Gujarat 389230"),
        "upi_id": settings.get("upi_id", "apexapatel316@okaxis"),
        "upi_payee_name": settings.get("upi_payee_name", "Dr Apkesha Patel Ayurveda"),
        "payment_policy": settings.get("payment_policy", "required_all"),
        "razorpay_configured": bool(key_id and key_secret),
        "slots_online": cfg["online_slots"],
        "slots_offline": cfg["offline_slots"],
        "booking_window_days": cfg["booking_window_days"]
    }

    if is_doctor_authenticated():
        public_doctor["razorpay_key_id"] = key_id if key_id else settings.get("razorpay_key_id", "")
        public_doctor["razorpay_key_secret"] = "••••••••••••" if key_secret else ""

    return jsonify({"success": True, "doctor": public_doctor})


# ============================================================
# API: DOCTOR AUTHENTICATION & BRUTE-FORCE LOCKOUT
# ============================================================
@app.route("/api/auth/login", methods=["POST"])
def api_auth_login():
    ip = get_client_ip()
    if not security_limiter.check_login_rate(ip):
        return jsonify({
            "success": False,
            "error": "Too many failed login attempts. Please try again after 15 minutes."
        }), 429

    if not db.has_doctor_users():
        return jsonify({
            "success": False,
            "error": "Doctor admin account is not configured. Set DOCTOR_ADMIN_USERNAME and DOCTOR_ADMIN_PASSWORD environment variables on the server."
        }), 503

    data = request.get_json(silent=True) or {}
    username = sanitize_text(data.get("username") or "", 50)
    password = (data.get("password") or "").strip()
    user_key = f"user:{username.lower()}" if username else ""

    if user_key and not security_limiter.check_login_rate(user_key):
        return jsonify({
            "success": False,
            "error": "Too many failed login attempts for this account. Please try again after 15 minutes."
        }), 429

    if not username or not password:
        security_limiter.record_failed_login(ip)
        if user_key:
            security_limiter.record_failed_login(user_key)
        return jsonify({"success": False, "error": "Invalid username or password."}), 401

    if db.verify_doctor_password(username, password):
        security_limiter.reset_login(ip)
        if user_key:
            security_limiter.reset_login(user_key)
        token = db.create_doctor_session(username)
        resp = make_response(jsonify({
            "success": True,
            "token": token,
            "user": {"username": username, "role": "doctor", "name": "Dr. Apkesha Patel"},
            "message": "Authenticated successfully"
        }))
        is_secure = request.scheme == "https" or request.headers.get("X-Forwarded-Proto") == "https"
        resp.set_cookie(
            "doc_auth_token",
            token,
            httponly=True,
            secure=is_secure,
            samesite="Lax",
            max_age=86400,
            path="/"
        )
        return resp
    else:
        security_limiter.record_failed_login(ip)
        if user_key:
            security_limiter.record_failed_login(user_key)
        return jsonify({"success": False, "error": "Invalid username or password."}), 401


@app.route("/api/auth/logout", methods=["POST"])
def api_auth_logout():
    token = get_auth_token()
    if token:
        db.revoke_doctor_session(token)
    resp = make_response(jsonify({"success": True, "message": "Logged out successfully"}))
    is_secure = request.scheme == "https" or request.headers.get("X-Forwarded-Proto") == "https"
    resp.set_cookie("doc_auth_token", "", httponly=True, secure=is_secure, samesite="Lax", max_age=0, path="/")
    return resp


@app.route("/api/auth/check", methods=["GET"])
def api_auth_check():
    token = get_auth_token()
    username = db.get_session_username(token) if token else None
    if username:
        return jsonify({"success": True, "authenticated": True, "username": username})
    return jsonify({"success": False, "authenticated": False}), 401


@app.route("/api/auth/change-password", methods=["POST"])
def api_auth_change_password():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Authentication required"}), 401

    data = request.get_json(silent=True) or {}
    current_password = (data.get("current_password") or "").strip()
    new_password = (data.get("new_password") or "").strip()
    confirm_password = (data.get("confirm_password") or "").strip()

    if not current_password or not new_password:
        return jsonify({"success": False, "error": "Current password and new password are required"}), 400
    if new_password != confirm_password:
        return jsonify({"success": False, "error": "New password and confirmation do not match"}), 400
    if len(new_password) < 8:
        return jsonify({"success": False, "error": "New password must be at least 8 characters long"}), 400

    token = get_auth_token()
    username = db.get_session_username(token)
    if not username:
        return jsonify({"success": False, "error": "Invalid session"}), 401

    if not db.verify_doctor_password(username, current_password):
        return jsonify({"success": False, "error": "Current password is incorrect"}), 401

    if db.set_doctor_password(username, new_password):
        db.revoke_other_doctor_sessions(username, keep_token=token)
        return jsonify({"success": True, "message": "Password changed successfully."})
    return jsonify({"success": False, "error": "Failed to update password"}), 500


# ============================================================
# API: SCHEDULE CONFIGURATION & SLOTS MANAGEMENT
# ============================================================
@app.route("/api/schedule/config", methods=["GET", "POST"])
def api_schedule_config():
    if request.method == "POST":
        if not is_doctor_authenticated():
            return jsonify({"success": False, "error": "Doctor authentication required"}), 401
        data = request.get_json(silent=True) or {}
        updated = db.update_schedule_config(data)
        return jsonify({"success": True, "config": updated, "blocked_dates": db.get_blocked_dates()})

    return jsonify({
        "success": True,
        "config": db.get_schedule_config(),
        "blocked_dates": db.get_blocked_dates()
    })


@app.route("/api/schedule/block-date", methods=["POST", "DELETE"])
def api_schedule_block_date():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    data = request.get_json(silent=True) or {}
    blocked_date = sanitize_text(data.get("date") or data.get("blocked_date") or "", 20)
    mode = sanitize_text(data.get("mode") or "all", 20)
    reason = sanitize_text(data.get("reason") or "Doctor unavailable", 200)

    if not blocked_date or not re.match(r'^\d{4}-\d{2}-\d{2}$', blocked_date):
        return jsonify({"success": False, "error": "Valid YYYY-MM-DD date is required"}), 400

    if request.method == "DELETE":
        db.remove_blocked_date(blocked_date, data.get("mode"))
        return jsonify({"success": True, "blocked_dates": db.get_blocked_dates()})

    db.add_blocked_date(blocked_date, mode, reason)
    return jsonify({"success": True, "blocked_dates": db.get_blocked_dates()})


def _redact_public_slot_pii(slots):
    """Strip patient names & appointment IDs from public unauthenticated slot views."""
    sanitized = []
    for s in slots:
        item = dict(s)
        item["booked_appointment_id"] = None
        item["patient_name"] = None
        sanitized.append(item)
    return sanitized


@app.route("/api/slots", methods=["GET"])
def api_get_slots():
    slot_date = request.args.get("date") or db.today_ist_str()
    mode = request.args.get("mode") or "online"
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', slot_date):
        return jsonify({"success": False, "error": "Invalid date format"}), 400
    slots = db.get_slots_for_date(slot_date, mode)
    if not is_doctor_authenticated():
        slots = _redact_public_slot_pii(slots)
    blocked_reason = db.is_date_blocked(slot_date, mode)
    return jsonify({
        "success": True,
        "date": slot_date,
        "mode": db.normalize_slot_mode(mode),
        "is_blocked": blocked_reason is not None,
        "blocked_reason": blocked_reason,
        "slots": slots
    })


@app.route("/api/slots/next", methods=["GET"])
def api_get_next_available_slots():
    today_dt = db.now_ist().date()
    today_str = today_dt.strftime("%Y-%m-%d")
    tomorrow_str = (today_dt + timedelta(days=1)).strftime("%Y-%m-%d")

    def find_earliest(mode_name):
        for offset in range(7):
            d_str = (today_dt + timedelta(days=offset)).strftime("%Y-%m-%d")
            day_slots = db.get_slots_for_date(d_str, mode_name)
            for s in day_slots:
                if s.get("is_available") and not s.get("is_booked"):
                    start_label = str(s.get("time_slot", "")).split("–")[0].split("-")[0].strip()
                    return {
                        "date": d_str,
                        "time_slot": s.get("time_slot"),
                        "start_time": start_label,
                        "is_today": d_str == today_str,
                        "is_tomorrow": d_str == tomorrow_str,
                    }
        return None

    return jsonify({
        "success": True,
        "today": today_str,
        "next_online": find_earliest("online"),
        "next_clinic": find_earliest("offline"),
    })


@app.route("/api/slots/week", methods=["GET"])
def api_get_week_slots():
    start_date = request.args.get("start")
    if start_date and not re.match(r'^\d{4}-\d{2}-\d{2}$', str(start_date)):
        return jsonify({"success": False, "error": "Invalid start date format"}), 400
    week = db.get_week_schedule(start_date)
    if not is_doctor_authenticated():
        for day in week:
            day["online"]["slots"] = _redact_public_slot_pii(day["online"]["slots"])
            day["offline"]["slots"] = _redact_public_slot_pii(day["offline"]["slots"])
    return jsonify({"success": True, "week": week})


@app.route("/api/slots/toggle", methods=["POST"])
def api_toggle_slot():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    data = request.get_json(silent=True) or {}
    slot_date = data.get("date") or data.get("slot_date")
    mode = data.get("mode") or "online"
    time_slot = data.get("time_slot") or data.get("time")
    is_available = data.get("is_available", True)

    if not slot_date or not time_slot:
        return jsonify({"success": False, "error": "Date and time slot required"}), 400

    db.toggle_slot_availability(slot_date, mode, time_slot, is_available)
    return jsonify({
        "success": True,
        "message": f"Slot {time_slot} updated to {'Available' if is_available else 'Blocked'}",
        "slots": db.get_slots_for_date(slot_date, mode)
    })


@app.route("/api/slots/day", methods=["POST"])
def api_toggle_day():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    data = request.get_json(silent=True) or {}
    slot_date = data.get("date") or data.get("slot_date")
    mode = data.get("mode") or "online"
    is_available = data.get("is_available", True)

    if not slot_date:
        return jsonify({"success": False, "error": "Date is required"}), 400

    db.toggle_day_availability(slot_date, mode, is_available)
    return jsonify({
        "success": True,
        "message": f"All slots on {slot_date} ({mode}) marked {'Available' if is_available else 'Off'}",
        "slots": db.get_slots_for_date(slot_date, mode)
    })


# ============================================================
# API: APPOINTMENTS
# ============================================================
ALLOWED_SEX_VALUES = {
    "male": "Male",
    "female": "Female",
    "other": "Other",
    "prefer not to say": "Prefer not to say",
}

PAST_MEDICAL_HISTORY_OPTIONS = {
    "Diabetes",
    "High Blood Pressure (Hypertension)",
    "Thyroid Disorder",
    "Heart Disease",
    "Asthma",
    "Kidney Disease",
    "Liver Disease",
    "Previous Surgery",
    "Allergies",
    "Other",
    "No Previous Medical History",
}

COMORBIDITY_OPTIONS = {
    "Diabetes Mellitus",
    "Hypertension",
    "Thyroid Disorders",
    "Cardiovascular Disease",
    "Chronic Kidney Disease",
    "Chronic Liver Disease",
    "Asthma / COPD",
    "Obesity",
    "Arthritis",
    "PCOS / PCOD",
    "Anemia",
    "Neurological Disorders",
    "Other",
    "None",
}

KNOWN_ALLERGY_STATUSES = {
    "": "",
    "no known allergies": "No known allergies",
    "known allergies": "Known allergies",
    "other / specify": "Other / Specify",
    "other": "Other / Specify",
}

SENSITIVE_INTAKE_FIELDS = (
    "patient_address",
    "past_medical_history",
    "comorbidities",
    "current_medications",
    "known_allergies",
    "assessment_data",
)


def _redact_intake_for_public(app_dict):
    """Strip sensitive clinical/address fields before returning appointments to public/patient endpoints."""
    if not isinstance(app_dict, dict):
        return app_dict
    sanitized = dict(app_dict)
    for k in SENSITIVE_INTAKE_FIELDS:
        sanitized.pop(k, None)
    return sanitized


def _validate_checklist_with_other(raw_val, allowed_options, exclusive_label, section_label, required=True):
    """Validate medical checklist ensuring at least one option (when required), no conflict with 'None', and valid 'Other' text."""
    if raw_val in (None, "", []):
        if required:
            return None, f"Please select at least one option in {section_label} (or '{exclusive_label}')."
        return {"selected": [], "other": ""}, None

    if isinstance(raw_val, str):
        try:
            raw_val = json.loads(raw_val)
        except Exception:
            items = [sanitize_text(x, 120) for x in raw_val.split(",") if sanitize_text(x, 120)]
            raw_val = {"selected": items, "other": ""}

    if isinstance(raw_val, list):
        selected_raw = raw_val
        other_raw = ""
    elif isinstance(raw_val, dict):
        selected_raw = raw_val.get("selected") or []
        other_raw = raw_val.get("other") or ""
    else:
        return None, f"Invalid {section_label} format."

    if not isinstance(selected_raw, list):
        return None, f"Invalid {section_label} selection list."

    allowed_lower = {opt.lower(): opt for opt in allowed_options}
    cleaned = []
    seen = set()
    for item in selected_raw:
        norm = sanitize_text(item, 120)
        if not norm:
            continue
        canonical = allowed_lower.get(norm.lower())
        if not canonical:
            return None, f"Unrecognized option '{norm}' in {section_label}."
        if canonical not in seen:
            seen.add(canonical)
            cleaned.append(canonical)

    if not cleaned and required:
        return None, f"Please select at least one option in {section_label} (or '{exclusive_label}')."

    if exclusive_label in seen and len(seen) > 1:
        return None, f"'{exclusive_label}' in {section_label} cannot be selected together with other conditions."

    other_text = sanitize_text(other_raw, 300)
    if "Other" in seen:
        if len(other_text) < 2:
            return None, f"Please specify the 'Other' condition in {section_label}."
    else:
        other_text = ""

    return {"selected": cleaned, "other": other_text}, None


def _validate_known_allergies(raw_val, required=True):
    if raw_val in (None, ""):
        if required:
            return None, "Please select a Known Allergies option."
        return {"status": "", "details": ""}, None
    if isinstance(raw_val, str):
        s = sanitize_text(raw_val, 500)
        if not s:
            if required:
                return None, "Please select a Known Allergies option."
            return {"status": "", "details": ""}, None
        if s.lower() == "no known allergies":
            return {"status": "No known allergies", "details": ""}, None
        return {"status": "Known allergies", "details": s}, None
    if not isinstance(raw_val, dict):
        return None, "Invalid Known Allergies format."

    raw_status = sanitize_text(raw_val.get("status") or "", 60).lower()
    canonical_status = KNOWN_ALLERGY_STATUSES.get(raw_status)
    if canonical_status is None:
        return None, "Invalid Known Allergies option."
    if required and not canonical_status:
        return None, "Please select a Known Allergies option."

    details = sanitize_text(raw_val.get("details") or "", 500)
    if canonical_status in ("Known allergies", "Other / Specify"):
        if len(details) < 2:
            return None, "Please specify details for your known allergies."
    else:
        details = ""
    return {"status": canonical_status, "details": details}, None


def _format_checklist_display(raw_val, empty_text="Not specified"):
    if not raw_val:
        return empty_text
    parsed = raw_val
    if isinstance(raw_val, str):
        try:
            parsed = json.loads(raw_val)
        except Exception:
            return raw_val.strip() or empty_text
    if isinstance(parsed, dict):
        selected = parsed.get("selected") or []
        other = (parsed.get("other") or "").strip()
        parts = [str(x) for x in selected if x != "Other"]
        if "Other" in selected or other:
            parts.append(f"Other: {other}" if other else "Other")
        return ", ".join(parts) if parts else empty_text
    if isinstance(parsed, list):
        return ", ".join(str(x) for x in parsed) if parsed else empty_text
    return str(parsed)


def _format_allergies_display(raw_val, empty_text="Not specified"):
    if not raw_val:
        return empty_text
    parsed = raw_val
    if isinstance(raw_val, str):
        try:
            parsed = json.loads(raw_val)
        except Exception:
            return raw_val.strip() or empty_text
    if isinstance(parsed, dict):
        status = (parsed.get("status") or "").strip()
        details = (parsed.get("details") or "").strip()
        if not status and not details:
            return empty_text
        if status == "No known allergies":
            return "No known allergies"
        return f"{status}: {details}" if (status and details) else (details or status)
    return str(parsed)


@app.route("/api/appointments", methods=["GET", "POST"])
def api_appointments():
    ip = get_client_ip()

    if request.method == "POST":
        if not security_limiter.check_rate(ip, "post_appointment", max_requests=15, window_seconds=60):
            return jsonify({"success": False, "error": "Too many booking requests. Please wait a moment."}), 429

        data = request.get_json(silent=True) or {}

        if not isinstance(data, dict):
            return jsonify({"success": False, "error": "Invalid JSON request body."}), 400

        patient_name = sanitize_text(data.get("patient_name") or data.get("name"), 100)
        raw_phone = sanitize_text(data.get("phone") or data.get("patient_phone"), 30)
        raw_age = data.get("patient_age") if "patient_age" in data else data.get("age")
        raw_sex = sanitize_text(data.get("patient_sex") or data.get("sex") or "", 40)
        patient_address = sanitize_text(data.get("patient_address") or data.get("address") or "", 500)
        consultation_mode = sanitize_text(data.get("consultation_mode") or data.get("mode") or "Online Video Call", 60)
        appointment_date = sanitize_text(data.get("appointment_date") or data.get("date"), 20)
        time_slot = sanitize_text(data.get("time_slot") or data.get("time"), 60)
        health_concern = sanitize_text(data.get("health_concern") or data.get("concern") or "", 100)
        email = sanitize_text(data.get("email") or "", 100)
        language = sanitize_text(data.get("language") or "English", 30)
        raw_reason = data.get("reason_for_consultation") or data.get("notes") or ""
        reason = sanitize_text(raw_reason, 1000).strip()
        current_medications = sanitize_text(data.get("current_medications") or "", 1000)

        if not health_concern:
            return jsonify({"success": False, "error": "Please select a Health Category."}), 400

        if not patient_name or len(patient_name) < 2:
            return jsonify({"success": False, "error": "Please enter the patient's full name (at least 2 characters)."}), 400

        # Validate patient age (required, integer 0..120)
        age_str = "" if raw_age is None else str(raw_age).strip()
        if isinstance(raw_age, bool) or not re.match(r'^\d+$', age_str):
            return jsonify({"success": False, "error": "Please enter a valid age in years between 0 and 120."}), 400
        patient_age = int(age_str)
        if patient_age < 0 or patient_age > 120:
            return jsonify({"success": False, "error": "Age must be between 0 and 120 years."}), 400

        # Validate sex (required)
        patient_sex = ALLOWED_SEX_VALUES.get(raw_sex.lower())
        if not patient_sex:
            return jsonify({"success": False, "error": "Please select the patient's sex."}), 400

        # Validate phone & email
        valid_phone = validate_indian_phone(raw_phone)
        if not valid_phone:
            return jsonify({"success": False, "error": "Please enter a valid 10-digit Indian mobile number (starting with 6, 7, 8, or 9)."}), 400

        if email and not validate_email(email):
            return jsonify({"success": False, "error": "Please enter a valid email address or leave it blank."}), 400

        # Validate address (required)
        if not patient_address or len(patient_address.strip()) < 10:
            return jsonify({"success": False, "error": "Please enter the complete patient address (house/street, city/village, district, state, PIN code)."}), 400

        # Validate compulsory clinical intake sections
        past_history, hist_err = _validate_checklist_with_other(
            data.get("past_medical_history"),
            PAST_MEDICAL_HISTORY_OPTIONS,
            "No Previous Medical History",
            "Past Medical History",
            required=True,
        )
        if hist_err:
            return jsonify({"success": False, "error": hist_err}), 400

        comorbidities, com_err = _validate_checklist_with_other(
            data.get("comorbidities"),
            COMORBIDITY_OPTIONS,
            "None",
            "Existing Comorbidities",
            required=True,
        )
        if com_err:
            return jsonify({"success": False, "error": com_err}), 400

        if not current_medications or len(current_medications.strip()) < 2:
            return jsonify({"success": False, "error": "Please enter your current medications (or type 'None')."}), 400

        known_allergies, allergy_err = _validate_known_allergies(data.get("known_allergies"), required=True)
        if allergy_err:
            return jsonify({"success": False, "error": allergy_err}), 400

        if not appointment_date or not re.match(r'^\d{4}-\d{2}-\d{2}$', appointment_date):
            return jsonify({"success": False, "error": "Please select a valid consultation date."}), 400

        today_str = db.today_ist_str()
        if appointment_date < today_str:
            return jsonify({"success": False, "error": "Past dates cannot be booked. Please choose today or a future date."}), 400

        if not time_slot:
            return jsonify({"success": False, "error": "Please select an available time slot."}), 400

        if not reason or len(reason) < 10:
            return jsonify({"success": False, "error": "Please enter a brief reason for consultation (at least 10 characters)."}), 400

        settings = db.get_settings()
        is_online = "online" in str(consultation_mode).lower()
        try:
            online_fee = float(settings.get("online_fee", 600))
        except Exception:
            online_fee = 600.0
        try:
            clinic_fee = float(settings.get("in_clinic_fee", 500))
        except Exception:
            clinic_fee = 500.0
        fee = online_fee if is_online else clinic_fee

        payment_policy = settings.get("payment_policy", "required_all")
        key_id, key_secret, _ = get_razorpay_credentials()
        razorpay_configured = bool(key_id and key_secret)

        app_id = f"AP-{secrets.randbelow(90000000) + 10000000}"

        canonical_mode = "Online Video Call" if is_online else "In-Person (Lunawada)"
        reserve_res = db.reserve_slot(appointment_date, canonical_mode, time_slot, app_id)
        if not reserve_res.get("success"):
            return jsonify({
                "success": False,
                "error": reserve_res.get("error", "The selected time slot is already taken or unavailable. Please choose another time.")
            }), 409

        formatted_phone = raw_phone if raw_phone.startswith("+") else f"+91 {valid_phone}"

        if payment_policy == "request_only":
            initial_status = "AWAITING_DOCTOR_APPROVAL"
            initial_pay_status = "Not Required"
        else:
            initial_status = "Pending Payment"
            initial_pay_status = "Created"

        appointment_data = {
            "id": app_id,
            "patient_name": patient_name,
            "phone": formatted_phone,
            "email": email,
            "language": language,
            "patient_age": patient_age,
            "patient_sex": patient_sex,
            "patient_address": patient_address,
            "past_medical_history": past_history,
            "comorbidities": comorbidities,
            "current_medications": current_medications,
            "known_allergies": known_allergies,
            "consultation_mode": canonical_mode,
            "appointment_date": appointment_date,
            "time_slot": time_slot,
            "health_concern": health_concern,
            "notes": reason,
            "reason_for_consultation": reason,
            "fee": fee,
            "status": initial_status,
            "payment_status": initial_pay_status,
            "assessment_data": data.get("assessment_data")
        }

        created = db.create_appointment(appointment_data)

        email_res = {"doctor_sent": False, "patient_sent": False}
        if payment_policy == "request_only":
            db.confirm_slot_booking(appointment_date, canonical_mode, time_slot, app_id)
            email_res = send_confirmation_emails(created, "REQUEST_ONLY")

        payment_required = (
            payment_policy == "required_all"
            or (payment_policy == "online_required_clinic_optional" and is_online)
        )
        allow_pay_at_clinic = (not is_online) and (payment_policy in ("online_required_clinic_optional", "request_only"))

        return jsonify({
            "success": True,
            "message": (
                "Appointment request submitted! Awaiting doctor confirmation."
                if payment_policy == "request_only"
                else "Slot reserved! Please complete payment to confirm your consultation."
            ),
            "appointment": _redact_intake_for_public(created),
            "reservation": reserve_res,
            "email_status": email_res,
            "payment_policy": payment_policy,
            "payment_required": payment_required,
            "allow_pay_at_clinic": allow_pay_at_clinic,
            "razorpay_configured": razorpay_configured
        }), 201

    # GET: Doctor full list OR patient self-verified single record
    if is_doctor_authenticated():
        phone = request.args.get("phone")
        date_filter = request.args.get("date")
        status = request.args.get("status")
        mode_filter = request.args.get("mode")
        search = request.args.get("search")
        try:
            raw_limit = int(request.args.get("limit", 300))
        except Exception:
            raw_limit = 300
        limit = max(1, min(500, raw_limit))
        results = db.get_appointments(
            phone=phone,
            date_filter=date_filter,
            status=status,
            mode_filter=mode_filter,
            search=search,
            limit=limit
        )
        return jsonify({"success": True, "count": len(results), "appointments": results})

    app_id = request.args.get("id") or request.args.get("app_id")
    phone = request.args.get("phone")
    if app_id and phone:
        if not security_limiter.check_rate(ip, "patient_lookup", max_requests=25, window_seconds=60):
            return jsonify({"success": False, "error": "Too many lookup requests. Please wait a moment."}), 429
        patient_app = db.get_patient_appointment(app_id, phone)
        if patient_app:
            return jsonify({"success": True, "count": 1, "appointments": [_redact_intake_for_public(patient_app)]})
        return jsonify({"success": False, "error": "Appointment not found or mobile number verification failed."}), 403

    return jsonify({
        "success": False,
        "error": "Unauthorized. Doctor authentication required to access patient consultation records."
    }), 401


@app.route("/api/appointments/<app_id>", methods=["GET", "PATCH", "DELETE"])
def api_appointment_detail(app_id):
    clean_id = str(app_id).strip()

    if request.method == "GET":
        if is_doctor_authenticated():
            appointment = db.get_appointment(clean_id)
            if not appointment:
                return jsonify({"success": False, "error": "Appointment not found"}), 404
            payments = db.get_payments_for_appointment(clean_id)
            return jsonify({"success": True, "appointment": appointment, "payments": payments})

        phone = request.args.get("phone")
        if phone:
            ip = get_client_ip()
            if not security_limiter.check_rate(ip, "patient_lookup", max_requests=25, window_seconds=60):
                return jsonify({"success": False, "error": "Too many lookup requests. Please wait a moment."}), 429
            appointment = db.get_patient_appointment(clean_id, phone)
            if appointment:
                payments = db.get_payments_for_appointment(clean_id)
                return jsonify({"success": True, "appointment": _redact_intake_for_public(appointment), "payments": payments})
            return jsonify({"success": False, "error": "Mobile number verification failed"}), 403

        return jsonify({"success": False, "error": "Doctor authentication or mobile verification required"}), 401

    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401

    if request.method == "PATCH":
        updates = request.get_json(silent=True) or {}
        clean_updates = {}
        for k, v in updates.items():
            clean_updates[k] = sanitize_text(v, 1000) if isinstance(v, str) else v
        updated = db.update_appointment(clean_id, clean_updates)
        if not updated:
            return jsonify({"success": False, "error": "Appointment not found"}), 404
        return jsonify({"success": True, "appointment": updated})

    elif request.method == "DELETE":
        existing = db.get_appointment(clean_id)
        if not existing:
            return jsonify({"success": False, "error": "Appointment not found"}), 404
        db.free_slot(clean_id)
        db.release_slot_reservation(clean_id)
        conn = db.get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM payments WHERE appointment_id = ?", (clean_id,))
        cursor.execute("DELETE FROM appointments WHERE id = ?", (clean_id,))
        conn.commit()
        conn.close()
        return jsonify({"success": True, "message": "Appointment deleted successfully"})


@app.route("/api/appointments/<app_id>/reschedule", methods=["POST"])
def api_appointment_reschedule(app_id):
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    data = request.get_json(silent=True) or {}
    new_date = sanitize_text(data.get("appointment_date") or data.get("date") or "", 20)
    new_slot = sanitize_text(data.get("time_slot") or data.get("slot") or "", 60)

    if not new_date or not re.match(r'^\d{4}-\d{2}-\d{2}$', new_date):
        return jsonify({"success": False, "error": "Valid appointment_date (YYYY-MM-DD) is required"}), 400
    if not new_slot:
        return jsonify({"success": False, "error": "time_slot is required"}), 400

    res = db.reschedule_appointment(app_id, new_date, new_slot)
    if not res.get("success"):
        return jsonify(res), 409
    return jsonify(res)


# ============================================================
# API: DOCTOR DECISION & REFUND
# ============================================================
@app.route("/api/doctor/decision", methods=["POST"])
def api_doctor_decision():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401

    body_json = request.get_json(silent=True) or {}
    app_id = request.args.get("id") or request.form.get("id") or body_json.get("id")
    action = request.args.get("action") or request.form.get("action") or body_json.get("action", "confirm")
    reason = sanitize_text(request.args.get("reason") or request.form.get("reason") or body_json.get("reason", ""), 500)

    if not app_id:
        return jsonify({"success": False, "error": "Appointment ID is required"}), 400

    decision_res = db.doctor_decision(app_id, action, reason)
    if not decision_res.get("success"):
        return jsonify(decision_res), 400

    app_row = decision_res["appointment"]
    settings = db.get_settings()
    is_confirmed = decision_res["action"] == "confirmed"

    clean_patient_phone = "".join(c for c in app_row["phone"] if c.isdigit())
    if not clean_patient_phone.startswith("91") and len(clean_patient_phone) == 10:
        clean_patient_phone = "91" + clean_patient_phone

    base_url = get_public_base_url()
    if is_confirmed:
        patient_msg = (
            f"Namaste {app_row['patient_name']},\n"
            f"Dr. Apkesha Patel has confirmed your appointment.\n"
            f"Ref ID: {app_row['id']}\n"
            f"Type: {app_row['consultation_mode']}\n"
            f"Date: {app_row['appointment_date']}\n"
            f"Time: {app_row['time_slot']}\n"
            + ("Video consultation link will be shared 15 minutes prior to your slot." if "Online" in app_row["consultation_mode"]
               else f"Clinic: {settings.get('clinic_address', 'Lunawada, Mahisagar, Gujarat 389230')}. Please arrive 10 mins prior.")
        )
    else:
        refund_id = app_row.get("refund_id") or ""
        patient_msg = (
            f"Namaste {app_row['patient_name']},\n"
            f"Regarding your appointment {app_row['id']} on {app_row['appointment_date']} ({app_row['time_slot']}): "
            f"Dr. Apkesha Patel is unavailable at this slot.\n"
            + (f"Refund Ref: {refund_id} (₹{float(app_row['fee']):.2f} initiated).\n" if refund_id else "")
            + f"You may select an alternate slot here: {base_url}/book-appointment"
        )

    patient_wa_url = f"https://wa.me/{clean_patient_phone}?text={urllib.parse.quote(patient_msg)}"
    return jsonify({
        **decision_res,
        "patient_whatsapp_url": patient_wa_url,
        "patient_whatsapp_msg": patient_msg,
        "whatsapp_url": patient_wa_url,
        "whatsapp_msg": patient_msg
    })


@app.route("/api/doctor/refund", methods=["POST"])
def api_doctor_refund():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required to issue refunds"}), 401

    data = request.get_json(silent=True) or {}
    app_id = data.get("appointment_id") or data.get("id")
    reason = sanitize_text(data.get("reason", "Doctor unavailable at requested time slot. 100% refund initiated."), 500)

    if not app_id:
        return jsonify({"success": False, "error": "appointment_id is required"}), 400

    appointment = db.get_appointment(app_id)
    if not appointment:
        return jsonify({"success": False, "error": "Appointment not found"}), 404

    razorpay_pay_id = appointment.get("razorpay_payment_id") or appointment.get("transaction_id")
    if razorpay_pay_id and str(razorpay_pay_id).startswith("pay_"):
        client, _, _ = get_razorpay_client()
        if client:
            try:
                amount_paise = int(round(float(appointment.get("fee", 500.0)) * 100))
                client.payment.refund(razorpay_pay_id, {
                    "amount": amount_paise,
                    "speed": "normal",
                    "notes": {"reason": reason, "appointment_id": app_id}
                })
            except Exception as exc:
                return jsonify({"success": False, "error": f"Razorpay refund failed: {exc}"}), 502

    refund_res = db.process_refund(app_id, reason)
    return jsonify({"success": True, "refund": refund_res})


# ============================================================
# API: ADMIN PATIENTS, PAYMENTS & STATS
# ============================================================
@app.route("/api/admin/stats", methods=["GET"])
def api_admin_stats():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    return jsonify({"success": True, "stats": db.get_stats()})


@app.route("/api/admin/patients", methods=["GET"])
def api_admin_patients():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    search = request.args.get("search")
    patients = db.get_patients_summary(search=search)
    return jsonify({"success": True, "count": len(patients), "patients": patients})


@app.route("/api/admin/payments", methods=["GET"])
def api_admin_payments():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    status_filter = request.args.get("status")
    payments = db.get_all_payments(status_filter=status_filter)
    return jsonify({"success": True, "count": len(payments), "payments": payments})


@app.route("/api/admin/email-logs", methods=["GET"])
def api_admin_email_logs():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    app_id = request.args.get("appointment_id")
    try:
        limit = max(1, min(200, int(request.args.get("limit", 50))))
    except Exception:
        limit = 50
    logs = db.get_email_logs(appointment_id=app_id, limit=limit)
    return jsonify({"success": True, "count": len(logs), "smtp_configured": is_smtp_configured(), "email_logs": logs})


# ============================================================
# API: PAYMENT GATEWAY (RAZORPAY SECURE INTEGRATION)
# ============================================================
@app.route("/api/payments/razorpay/create-order", methods=["POST"])
def api_razorpay_create_order():
    """
    Creates an authentic Razorpay order using server-side Razorpay Secret Key.
    NEVER fabricates fake order IDs or keys if credentials are missing.
    """
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "razorpay_create_order", max_requests=25, window_seconds=60):
        return jsonify({"success": False, "error": "Too many payment initialization requests. Please wait a moment."}), 429
    data = request.get_json(silent=True) or {}
    app_id = data.get("appointment_id") if isinstance(data, dict) else None
    if not app_id or not isinstance(app_id, str):
        return jsonify({"success": False, "error": "appointment_id is required"}), 400
    app_id = app_id.strip()

    appointment = db.get_appointment(app_id)
    if not appointment:
        return jsonify({"success": False, "error": "Appointment not found"}), 404

    if db.is_payment_already_recorded(appointment["id"]):
        return jsonify({
            "success": False,
            "already_paid": True,
            "error": "Payment has already been completed and verified for this appointment."
        }), 409

    if (appointment.get("status") or "").lower() not in ("confirmed", "completed"):
        reserve_res = db.reserve_slot(
            appointment["appointment_date"],
            appointment["consultation_mode"],
            appointment["time_slot"],
            appointment["id"]
        )
        if not reserve_res.get("success"):
            return jsonify({
                "success": False,
                "error": reserve_res.get("error", "This time slot is no longer available. Please choose a new slot and book again.")
            }), 409

    client, key_id, key_secret = get_razorpay_client()
    if not client or not key_id or not key_secret:
        return jsonify({
            "success": False,
            "configured": False,
            "missing_env": ["RAZORPAY_KEY_ID", "RAZORPAY_KEY_SECRET"],
            "error": "Online payment gateway is not configured yet. Please set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET environment variables on the server."
        }), 503

    fee = float(appointment["fee"])
    amount_paise = int(round(fee * 100))
    receipt = f"RCP-{appointment['id'].replace('AP-', '')}"[:40]

    try:
        rzp_order = client.order.create(data={
            "amount": amount_paise,
            "currency": "INR",
            "receipt": receipt,
            "notes": {
                "appointment_id": appointment["id"],
                "patient_name": appointment["patient_name"],
                "consultation_mode": appointment["consultation_mode"]
            }
        })
        order_id = rzp_order.get("id")
        if not order_id:
            return jsonify({"success": False, "error": "Razorpay did not return an order_id"}), 502
    except Exception as exc:
        return jsonify({
            "success": False,
            "configured": True,
            "error": f"Unable to initialize Razorpay order: {exc}"
        }), 502

    db.record_razorpay_order(appointment["id"], order_id, fee, "INR")

    settings = db.get_settings()
    order_resp = {
        "success": True,
        "key": key_id,
        "amount": amount_paise,
        "currency": "INR",
        "order_id": order_id,
        "receipt": receipt,
        "doctor_name": settings.get("doctor_name", "Dr. Apkesha Patel"),
        "description": f"Ayurvedic Consultation ({appointment['id']})",
        "appointment_id": appointment["id"],
        "notes": {
            "appointment_id": appointment["id"],
            "doctor": "Dr. Apkesha Patel",
            "clinic": "Lunawada, Mahisagar, Gujarat"
        }
    }
    if is_doctor_authenticated():
        order_resp["prefill"] = {
            "name": appointment["patient_name"],
            "contact": appointment["phone"],
            "email": appointment.get("email", "")
        }
    return jsonify(order_resp)


@app.route("/api/payments/razorpay/verify", methods=["POST"])
def api_razorpay_verify():
    """
    Server-side HMAC SHA256 verification of Razorpay payment signature.
    Prevents duplicate payment processing and rejects unverified signatures.
    """
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "razorpay_verify", max_requests=25, window_seconds=60):
        return jsonify({"success": False, "error": "Too many verification requests. Please wait a moment."}), 429
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"success": False, "error": "Invalid JSON body"}), 400
    appointment_id = data.get("appointment_id")
    if not isinstance(appointment_id, str) or not appointment_id.strip():
        return jsonify({"success": False, "error": "appointment_id is required"}), 400
    appointment_id = appointment_id.strip()
    razorpay_order_id = str(data.get("razorpay_order_id") or data.get("order_id") or "").strip()
    razorpay_payment_id = str(data.get("razorpay_payment_id") or data.get("payment_id") or "").strip()
    razorpay_signature = str(data.get("razorpay_signature") or data.get("signature") or "").strip()
    payment_method = sanitize_text(data.get("payment_method") or "Razorpay Online", 60)

    appointment = db.get_appointment(appointment_id)
    if not appointment:
        storage = db.get_storage_info()
        err_msg = (
            "Appointment not found in temporary database across serverless requests. Set a valid PostgreSQL DATABASE_URL in Vercel Production Environment Variables and redeploy."
            if not storage["persistent"]
            else "Appointment not found"
        )
        return jsonify({"success": False, "error": err_msg}), 404

    if not razorpay_payment_id or not razorpay_order_id or not razorpay_signature:
        return jsonify({
            "success": False,
            "error": "Missing required Razorpay verification parameters (order_id, payment_id, signature)."
        }), 400

    # Prevent cross-appointment replay of a payment_id belonging to another consultation
    owner_app_id = db.get_payment_owner_appointment(razorpay_payment_id)
    if owner_app_id and owner_app_id != appointment["id"]:
        return jsonify({
            "success": False,
            "error": "This payment ID is already linked to another appointment."
        }), 409

    # Idempotent check to prevent duplicate processing for the same appointment
    if db.is_payment_already_recorded(appointment["id"], payment_id=razorpay_payment_id):
        return jsonify({
            "success": True,
            "already_verified": True,
            "message": "Payment already verified and appointment confirmed.",
            "appointment": _redact_intake_for_public(appointment),
            "payment": {
                "payment_id": appointment.get("razorpay_payment_id") or razorpay_payment_id,
                "order_id": appointment.get("order_id") or razorpay_order_id,
                "status": "SUCCESS",
                "receipt_url": f"/api/payments/{appointment['id']}/receipt.pdf?phone={urllib.parse.quote(appointment['phone'])}",
                "invoice_url": f"/api/payments/{appointment['id']}/invoice?phone={urllib.parse.quote(appointment['phone'])}"
            }
        })

    # Verify order_id matches an initialized order for this appointment
    stored_order_id = (appointment.get("order_id") or "").strip()
    if not stored_order_id or stored_order_id != razorpay_order_id:
        db.record_razorpay_failure(appointment_id, razorpay_order_id, "ORDER_MISMATCH", "Order ID missing or does not match appointment record")
        return jsonify({"success": False, "error": "Order ID mismatch or missing order initialization. Payment verification rejected."}), 400

    _, key_id, key_secret = get_razorpay_credentials()
    client, _, _ = get_razorpay_client()

    if not key_secret:
        return jsonify({
            "success": False,
            "error": "Server Razorpay secret key is not configured; cannot verify signature."
        }), 503

    msg = f"{razorpay_order_id}|{razorpay_payment_id}".encode("utf-8")
    computed_sig = hmac.new(key_secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()
    is_valid = hmac.compare_digest(computed_sig, razorpay_signature)

    if not is_valid and client:
        try:
            client.utility.verify_payment_signature({
                "razorpay_order_id": razorpay_order_id,
                "razorpay_payment_id": razorpay_payment_id,
                "razorpay_signature": razorpay_signature
            })
            is_valid = True
        except Exception:
            is_valid = False

    if not is_valid:
        db.record_razorpay_failure(appointment_id, razorpay_order_id, "SIGNATURE_VERIFICATION_FAILED", "Cryptographic signature mismatch")
        return jsonify({
            "success": False,
            "error": "Payment verification failed: cryptographic signature invalid. Transaction rejected."
        }), 400

    # Fetch payment details from Razorpay if live API is reachable to verify amount & method
    verified_method = payment_method
    if client and str(razorpay_payment_id).startswith("pay_") and not str(razorpay_payment_id).startswith("pay_test_"):
        try:
            rzp_pay = client.payment.fetch(razorpay_payment_id)
            expected_paise = int(round(float(appointment["fee"]) * 100))
            if rzp_pay.get("amount") and int(rzp_pay["amount"]) != expected_paise:
                db.record_razorpay_failure(appointment_id, razorpay_order_id, "AMOUNT_MISMATCH", "Paid amount does not match consultation fee")
                return jsonify({"success": False, "error": "Paid amount mismatch. Transaction rejected."}), 400
            if rzp_pay.get("status") not in ("captured", "authorized"):
                db.record_razorpay_failure(appointment_id, razorpay_order_id, "PAYMENT_NOT_CAPTURED", f"Razorpay status: {rzp_pay.get('status')}")
                return jsonify({"success": False, "error": f"Payment not completed (status: {rzp_pay.get('status')})."}), 400
            if rzp_pay.get("method"):
                verified_method = f"Razorpay ({rzp_pay.get('method').upper()})"
        except Exception:
            pass

    updated_app = db.record_razorpay_success(
        appointment_id=appointment_id,
        order_id=razorpay_order_id,
        payment_id=razorpay_payment_id,
        signature=razorpay_signature,
        payment_method=verified_method,
        payer_details={
            "patient_name": appointment["patient_name"],
            "phone": appointment["phone"],
            "email": appointment.get("email", ""),
            "payment_id": razorpay_payment_id
        }
    )

    email_res = send_confirmation_emails(updated_app, razorpay_payment_id)

    return jsonify({
        "success": True,
        "message": "Payment verified and appointment confirmed successfully!",
        "appointment": _redact_intake_for_public(updated_app),
        "email_status": email_res,
        "payment": {
            "payment_id": razorpay_payment_id,
            "order_id": razorpay_order_id,
            "payment_method": verified_method,
            "status": "SUCCESS",
            "receipt_url": f"/api/payments/{appointment_id}/receipt.pdf?phone={urllib.parse.quote(appointment['phone'])}",
            "invoice_url": f"/api/payments/{appointment_id}/invoice?phone={urllib.parse.quote(appointment['phone'])}"
        }
    })


@app.route("/api/payments/razorpay/failed", methods=["POST"])
def api_razorpay_failed():
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "razorpay_create_order", max_requests=25, window_seconds=60):
        return jsonify({"success": False, "error": "Too many payment initialization requests. Please wait a moment."}), 429
    data = request.get_json(silent=True) or {}
    app_id = data.get("appointment_id") if isinstance(data, dict) else None
    if not app_id or not isinstance(app_id, str):
        return jsonify({"success": False, "error": "appointment_id is required"}), 400
    app_id = app_id.strip()
    app_row = db.get_appointment(app_id)
    if not app_row:
        return jsonify({"success": False, "error": "Appointment not found"}), 404
    cur_status = (app_row.get("status") or "").lower()
    cur_pay = (app_row.get("payment_status") or "").lower()
    if cur_status in ("confirmed", "completed", "refunded") or cur_pay in ("successful", "paid", "success"):
        return jsonify({"success": False, "error": "Cannot modify an already confirmed or settled consultation."}), 409

    db.record_razorpay_failure(
        app_id,
        order_id=data.get("order_id") or app_row.get("order_id"),
        error_code=sanitize_text(data.get("error_code") or "GATEWAY_FAILED", 80),
        error_desc=sanitize_text(data.get("error_description") or "Payment failed or declined", 300),
        cancelled=False
    )
    return jsonify({
        "success": True,
        "message": "Payment failure recorded and slot reservation released.",
        "appointment": _redact_intake_for_public(db.get_appointment(app_id))
    })


@app.route("/api/payments/razorpay/cancelled", methods=["POST"])
def api_razorpay_cancelled():
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "razorpay_create_order", max_requests=25, window_seconds=60):
        return jsonify({"success": False, "error": "Too many payment initialization requests. Please wait a moment."}), 429
    data = request.get_json(silent=True) or {}
    app_id = data.get("appointment_id") if isinstance(data, dict) else None
    if not app_id or not isinstance(app_id, str):
        return jsonify({"success": False, "error": "appointment_id is required"}), 400
    app_id = app_id.strip()
    app_row = db.get_appointment(app_id)
    if not app_row:
        return jsonify({"success": False, "error": "Appointment not found"}), 404
    cur_status = (app_row.get("status") or "").lower()
    cur_pay = (app_row.get("payment_status") or "").lower()
    if cur_status in ("confirmed", "completed", "refunded") or cur_pay in ("successful", "paid", "success"):
        return jsonify({"success": False, "error": "Cannot cancel an already confirmed or settled consultation."}), 409

    db.record_razorpay_failure(
        app_id,
        order_id=data.get("order_id") or app_row.get("order_id"),
        error_code="USER_CANCELLED",
        error_desc="Patient cancelled or closed payment checkout",
        cancelled=True
    )
    return jsonify({
        "success": True,
        "message": "Payment cancelled and slot released.",
        "appointment": _redact_intake_for_public(db.get_appointment(app_id))
    })


@app.route("/api/payments/pay-at-clinic", methods=["POST"])
def api_pay_at_clinic():
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "razorpay_create_order", max_requests=25, window_seconds=60):
        return jsonify({"success": False, "error": "Too many payment initialization requests. Please wait a moment."}), 429
    data = request.get_json(silent=True) or {}
    app_id = data.get("appointment_id") if isinstance(data, dict) else None
    if not app_id or not isinstance(app_id, str):
        return jsonify({"success": False, "error": "appointment_id is required"}), 400
    app_id = app_id.strip()

    appointment = db.get_appointment(app_id)
    if not appointment:
        return jsonify({"success": False, "error": "Appointment not found"}), 404
    cur_status = (appointment.get("status") or "").lower()
    cur_pay = (appointment.get("payment_status") or "").lower()
    if cur_status in ("confirmed", "completed", "refunded") or cur_pay in ("successful", "paid", "success", "pay_at_clinic"):
        return jsonify({"success": False, "error": "This consultation is already confirmed or settled."}), 409

    settings = db.get_settings()
    policy = settings.get("payment_policy", "required_all")
    is_online = "online" in str(appointment.get("consultation_mode", "")).lower()

    if is_online or policy == "required_all":
        return jsonify({
            "success": False,
            "error": "Online payment is required for this consultation type under current clinic policy."
        }), 403

    transaction_ref = f"CLINIC-SLIP-{appointment['id']}"
    payment_record = db.record_payment(
        appointment_id=appointment["id"],
        amount=float(appointment["fee"]),
        payment_method="cash_at_clinic",
        provider="In-Clinic Desk",
        transaction_ref=transaction_ref,
        payer_details={"payment_terms": "Pay Cash / UPI at Lunawada Clinic Reception Desk"},
        status="PENDING_CLINIC"
    )
    updated_app = db.get_appointment(appointment["id"])
    email_res = send_confirmation_emails(updated_app, transaction_ref)
    return jsonify({
        "success": True,
        "message": "In-person appointment booked! Please pay the fee at the Lunawada clinic desk upon arrival.",
        "email_status": email_res,
        "payment": payment_record,
        "appointment": _redact_intake_for_public(updated_app)
    })


@app.route("/api/payments/razorpay/webhook", methods=["POST"])
def api_razorpay_webhook():
    raw_body = request.get_data()
    webhook_signature = request.headers.get("X-Razorpay-Signature", "")
    webhook_secret = (os.environ.get("RAZORPAY_WEBHOOK_SECRET") or "").strip()

    if not webhook_secret or webhook_secret.startswith("whsec_your_"):
        return jsonify({"status": "error", "message": "Razorpay webhook secret is not configured on the server"}), 503

    if not webhook_signature:
        return jsonify({"status": "error", "message": "Missing X-Razorpay-Signature"}), 400
    expected_sig = hmac.new(webhook_secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_sig, webhook_signature):
        return jsonify({"status": "error", "message": "Invalid webhook signature"}), 400

    try:
        payload = json.loads(raw_body.decode("utf-8")) if raw_body else {}
    except Exception:
        return jsonify({"status": "error", "message": "Invalid JSON body"}), 400

    event_id = payload.get("id") or payload.get("event_id")
    event_type = payload.get("event") or payload.get("event_type")

    if event_id and db.is_webhook_event_processed(event_id):
        return jsonify({"status": "ignored", "message": f"Event {event_id} already processed"}), 200

    if event_type in ("payment.captured", "order.paid"):
        payment_entity = payload.get("payload", {}).get("payment", {}).get("entity", {})
        order_entity = payload.get("payload", {}).get("order", {}).get("entity", {})
        payment_id = payment_entity.get("id")
        order_id = payment_entity.get("order_id") or order_entity.get("id")
        notes = payment_entity.get("notes", {}) or order_entity.get("notes", {})
        appointment_id = notes.get("appointment_id")

        if appointment_id:
            app_row = db.get_appointment(appointment_id)
            if app_row and not db.is_payment_already_recorded(appointment_id, payment_id=payment_id):
                db.record_razorpay_success(
                    appointment_id=appointment_id,
                    order_id=order_id,
                    payment_id=payment_id,
                    signature="webhook_verified",
                    payment_method=payment_entity.get("method", "razorpay"),
                    payer_details=payment_entity
                )
                send_confirmation_emails(db.get_appointment(appointment_id), payment_id)

    elif event_type == "payment.failed":
        payment_entity = payload.get("payload", {}).get("payment", {}).get("entity", {})
        notes = payment_entity.get("notes", {})
        appointment_id = notes.get("appointment_id")
        if appointment_id:
            db.record_razorpay_failure(
                appointment_id,
                payment_entity.get("order_id"),
                payment_entity.get("error_code"),
                payment_entity.get("error_description")
            )

    elif event_type == "refund.processed":
        refund_entity = payload.get("payload", {}).get("refund", {}).get("entity", {})
        payment_id = refund_entity.get("payment_id")
        if payment_id:
            conn = db.get_db()
            cursor = conn.cursor()
            cursor.execute("SELECT appointment_id FROM payments WHERE payment_id = ? OR transaction_ref = ?", (payment_id, payment_id))
            row = cursor.fetchone()
            conn.close()
            if row:
                db.process_refund(row["appointment_id"], "Refund processed via Razorpay webhook")

    if event_id:
        db.record_webhook_event(event_id, event_type or "unknown", payload)

    return jsonify({"status": "success", "message": "Webhook processed successfully"}), 200


@app.route("/api/payments/verify", methods=["POST"])
def api_payment_verify_disabled():
    """
    Security guard: Direct unverified payment submission is disabled.
    Only Razorpay cryptographic verification (/api/payments/razorpay/verify)
    or eligible clinic arrival booking (/api/payments/pay-at-clinic) is permitted.
    """
    data = request.get_json(silent=True) or {}
    if data.get("payment_method") == "cash_at_clinic":
        return api_pay_at_clinic()
    return jsonify({
        "success": False,
        "error": "Direct unverified payment capture is disabled for security. Please complete payment via Razorpay Checkout."
    }), 400


# ============================================================
# TRANSACTIONAL EMAIL NOTIFICATIONS
# ============================================================
def _format_ist_timestamp(ts_val):
    if ts_val is None or ts_val == "":
        return db.now_ist().strftime("%d %b %Y, %I:%M %p IST")
    try:
        if isinstance(ts_val, (int, float)):
            return datetime.fromtimestamp(float(ts_val), db.IST).strftime("%d %b %Y, %I:%M %p IST")
        s = str(ts_val).strip()
        if s.replace(".", "", 1).isdigit():
            return datetime.fromtimestamp(float(s), db.IST).strftime("%d %b %Y, %I:%M %p IST")
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=db.IST)
        return dt.astimezone(db.IST).strftime("%d %b %Y, %I:%M %p IST")
    except Exception:
        return str(ts_val)


def send_confirmation_emails(appointment, payment_id):
    result = {"doctor_sent": False, "patient_sent": False}
    if not appointment:
        return result

    app_id = appointment["id"]
    settings = db.get_settings()
    doctor_email = settings.get("email", "apexapatel316@gmail.com")
    base_url = get_public_base_url()

    reason = appointment.get("reason_for_consultation") or appointment.get("notes") or "Not specified"
    pay_method = appointment.get("payment_method") or "Razorpay Online"
    pay_status = appointment.get("payment_status") or "Successful"
    pay_status_l = str(pay_status).lower()
    app_status_l = str(appointment.get("status") or "").lower()
    is_paid = pay_status_l in ("successful", "paid", "success") and app_status_l in ("confirmed", "completed")
    is_pay_at_clinic = (
        pay_status_l == "pay_at_clinic"
        or "clinic" in pay_status_l
        or str(pay_method).lower() == "cash_at_clinic"
        or str(payment_id or "").startswith("CLINIC-SLIP-")
    )
    fee_val = float(appointment.get("fee") or 0)
    amount_str = f"Rs. {fee_val:.2f}"
    patient_email = (appointment.get("email") or "").strip()
    is_online = "online" in str(appointment["consultation_mode"]).lower()
    clinic_addr = settings.get("clinic_address", "Lunawada, Mahisagar, Gujarat 389230")

    pdf_attachment = None
    if is_paid:
        try:
            payments = db.get_payments_for_appointment(app_id)
            payment_obj = payments[0] if payments else {
                "payment_id": payment_id or appointment.get("transaction_id") or f"TXN-{app_id}",
                "receipt_number": f"RCP-{db.now_ist().strftime('%Y%m')}-{app_id.replace('AP-', '')}"
            }
            pdf_bytes = generate_pdf_receipt(appointment, payment_obj, settings)
            pdf_attachment = (f"Receipt_{app_id}.pdf", pdf_bytes)
        except Exception as _pdf_err:
            print(f"[WARN] Could not generate PDF attachment for {app_id}: {_pdf_err}")

    safe_app_id = html.escape(str(app_id))
    safe_name = html.escape(str(appointment.get("patient_name") or ""))
    safe_phone = html.escape(str(appointment.get("phone") or ""))
    safe_pemail = html.escape(patient_email or "Not provided")
    safe_mode = html.escape(str(appointment.get("consultation_mode") or ""))
    safe_date = html.escape(str(appointment.get("appointment_date") or ""))
    safe_slot = html.escape(str(appointment.get("time_slot") or ""))
    safe_reason = html.escape(str(reason))
    safe_txn = html.escape(str(payment_id or appointment.get("transaction_id") or ""))
    safe_method = html.escape(str(pay_method))
    safe_pay_status = html.escape(str(pay_status))
    safe_addr = html.escape(str(clinic_addr))

    age_str = f"{appointment.get('patient_age')} yrs" if appointment.get("patient_age") is not None else "Not provided"
    sex_str = appointment.get("patient_sex") or "Not provided"
    p_addr_str = appointment.get("patient_address") or "Not provided"
    hist_str = _format_checklist_display(appointment.get("past_medical_history"))
    comorb_str = _format_checklist_display(appointment.get("comorbidities"))
    meds_str = (appointment.get("current_medications") or "").strip() or "Not specified"
    allergies_str = _format_allergies_display(appointment.get("known_allergies"))

    safe_age_sex = html.escape(f"{age_str} • {sex_str}")
    safe_paddr = html.escape(str(p_addr_str)).replace("\n", "<br/>")
    safe_hist = html.escape(str(hist_str))
    safe_comorb = html.escape(str(comorb_str))
    safe_meds = html.escape(str(meds_str)).replace("\n", "<br/>")
    safe_allergies = html.escape(str(allergies_str))

    if is_paid:
        doc_subject = f"Confirmed Booking & Payment – {app_id} ({appointment['patient_name']})"
        doc_heading = "New Paid Consultation Confirmed"
        doc_intro = "Namaste Dr. Apkesha Patel, a patient consultation has been paid and confirmed."
    elif is_pay_at_clinic:
        doc_subject = f"In-Person Clinic Booking (Pay at Clinic) – {app_id} ({appointment['patient_name']})"
        doc_heading = "New In-Person Clinic Booking"
        doc_intro = "Namaste Dr. Apkesha Patel, a patient booked an in-person clinic visit (fee payable at reception)."
    else:
        doc_subject = f"Appointment Request Received – {app_id} ({appointment['patient_name']})"
        doc_heading = "New Appointment Request Received"
        doc_intro = "Namaste Dr. Apkesha Patel, a new consultation request was submitted."

    if not db.is_email_already_sent(app_id, "DOCTOR_NOTIFICATION"):
        doctor_body = f"""DR. APKESHA PATEL | CONSULTATION NOTIFICATION

Appointment Reference: {app_id}
Patient Name: {appointment['patient_name']}
Age / Sex: {age_str} | {sex_str}
Patient Phone: {appointment['phone']}
Patient Email: {patient_email or 'Not provided'}
Patient Address: {p_addr_str}
Consultation Type: {appointment['consultation_mode']}
Consultation Date: {appointment['appointment_date']}
Consultation Time: {appointment['time_slot']}
Brief Reason for Consultation: {reason}
Past Medical History: {hist_str}
Existing Comorbidities: {comorb_str}
Current Medications: {meds_str}
Known Allergies: {allergies_str}
Payment Transaction ID: {payment_id}
Payment Method: {pay_method}
Amount: {amount_str}
Payment Status: {pay_status}

Manage in Doctor Portal:
{base_url}/admin
"""
        doctor_html = f"""<!DOCTYPE html>
<html>
<body style="margin:0;padding:24px;background-color:#F8F5EE;font-family:Arial,Helvetica,sans-serif;color:#1F2937;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:620px;margin:0 auto;background:#FFFFFF;border-radius:16px;overflow:hidden;border:1px solid #E5E7EB;">
    <tr>
      <td style="background:#174C3C;padding:24px 28px;color:#FFFFFF;">
        <p style="margin:0;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:#E5E7EB;font-weight:bold;">AYURVEDA APEKSHA • DOCTOR NOTIFICATION</p>
        <h2 style="margin:6px 0 0;font-size:20px;font-weight:bold;color:#FFFFFF;">{html.escape(doc_heading)}</h2>
      </td>
    </tr>
    <tr>
      <td style="padding:24px 28px;">
        <p style="margin:0 0 16px;font-size:14px;color:#374151;">{html.escape(doc_intro)}</p>
        <table width="100%" cellspacing="0" cellpadding="8" style="border-collapse:collapse;font-size:13px;border:1px solid #E5E7EB;">
          <tr style="background:#F9FAFB;"><td style="width:42%;font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Appointment Reference</td><td style="border-bottom:1px solid #E5E7EB;font-weight:bold;color:#174C3C;">{safe_app_id}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Patient Name</td><td style="border-bottom:1px solid #E5E7EB;">{safe_name}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Age &amp; Sex</td><td style="border-bottom:1px solid #E5E7EB;">{safe_age_sex}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Patient Contact</td><td style="border-bottom:1px solid #E5E7EB;">{safe_phone} &bull; {safe_pemail}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Patient Address</td><td style="border-bottom:1px solid #E5E7EB;">{safe_paddr}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Consultation Type</td><td style="border-bottom:1px solid #E5E7EB;">{safe_mode}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Date &amp; Time</td><td style="border-bottom:1px solid #E5E7EB;">{safe_date} &bull; {safe_slot}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Brief Reason for Consultation</td><td style="border-bottom:1px solid #E5E7EB;">{safe_reason}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Past Medical History</td><td style="border-bottom:1px solid #E5E7EB;">{safe_hist}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Existing Comorbidities</td><td style="border-bottom:1px solid #E5E7EB;">{safe_comorb}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Current Medications</td><td style="border-bottom:1px solid #E5E7EB;">{safe_meds}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Known Allergies</td><td style="border-bottom:1px solid #E5E7EB;">{safe_allergies}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Payment Transaction ID</td><td style="border-bottom:1px solid #E5E7EB;font-family:monospace;">{safe_txn}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Payment Method</td><td style="border-bottom:1px solid #E5E7EB;">{safe_method}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Consultation Fee</td><td style="border-bottom:1px solid #E5E7EB;font-weight:bold;color:#174C3C;">{amount_str}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;">Payment Status</td><td style="font-weight:bold;color:#047857;">{safe_pay_status}</td></tr>
        </table>
        <p style="margin:22px 0 0;">
          <a href="{html.escape(base_url)}/admin" style="display:inline-block;background:#174C3C;color:#FFFFFF;text-decoration:none;padding:12px 22px;border-radius:10px;font-weight:bold;font-size:13px;">Open Doctor Portal &amp; Download Receipt</a>
        </p>
      </td>
    </tr>
  </table>
</body>
</html>"""
        result["doctor_sent"] = _dispatch_email(
            doctor_email, doc_subject, doctor_body, app_id, "DOCTOR_NOTIFICATION",
            html_body=doctor_html, pdf_attachment=pdf_attachment
        )

    if patient_email and not db.is_email_already_sent(app_id, "PATIENT_CONFIRMATION"):
        phone_q = urllib.parse.quote(str(appointment.get("phone") or ""))
        app_q = urllib.parse.quote(app_id)
        receipt_url = f"{base_url}/api/payments/{app_q}/receipt.pdf?phone={phone_q}"
        invoice_url = f"{base_url}/api/payments/{app_q}/invoice?phone={phone_q}"
        instruction_text = (
            "Video call link (Google Meet / WhatsApp Video) will be shared 15 minutes before your scheduled slot."
            if is_online else
            f"Please arrive 10 minutes prior to your scheduled slot at: {clinic_addr}."
        )
        if is_paid:
            patient_subject = f"Consultation Confirmed & Receipt – Dr. Apkesha Patel [{app_id}]"
            patient_badge = "DR. APKESHA PATEL (BAMS) &bull; BOOKING CONFIRMED"
            patient_heading = "Ayurvedic Consultation Confirmation"
            patient_intro = f"Namaste <strong>{safe_name}</strong>, thank you for completing your booking and payment. Your consultation slot is confirmed and your official PDF receipt is attached."
            doc_cta_label = "Download PDF Payment Receipt"
            doc_cta_url = receipt_url
            fee_row_label = "Amount Paid"
        elif is_pay_at_clinic:
            patient_subject = f"Clinic Booking Received (Pay at Clinic) – Dr. Apkesha Patel [{app_id}]"
            patient_badge = "DR. APKESHA PATEL (BAMS) &bull; CLINIC BOOKING RECEIVED"
            patient_heading = "In-Person Clinic Booking Slip"
            patient_intro = f"Namaste <strong>{safe_name}</strong>, your in-person consultation request has been received. Please pay <strong>{html.escape(amount_str)}</strong> at the Lunawada clinic desk upon arrival."
            doc_cta_label = "View Booking Slip"
            doc_cta_url = invoice_url
            fee_row_label = "Fee Payable at Clinic"
        else:
            patient_subject = f"Appointment Request Received – Dr. Apkesha Patel [{app_id}]"
            patient_badge = "DR. APKESHA PATEL (BAMS) &bull; REQUEST RECEIVED"
            patient_heading = "Appointment Request Summary"
            patient_intro = f"Namaste <strong>{safe_name}</strong>, your consultation request has been received and is awaiting confirmation from Dr. Apkesha Patel's clinic desk."
            doc_cta_label = "View Appointment Summary"
            doc_cta_url = invoice_url
            fee_row_label = "Consultation Fee"

        patient_body = f"""Namaste {appointment['patient_name']},

{('Your consultation with Dr. Apkesha Patel (BAMS, AYUSH Medical Officer) is confirmed.' if is_paid else 'Your appointment request with Dr. Apkesha Patel (BAMS) has been recorded.')}

• Appointment Reference: {app_id}
• Patient Name: {appointment['patient_name']}
• Contact Number: {appointment['phone']}
• Consultation Type: {appointment['consultation_mode']}
• Date & Time: {appointment['appointment_date']} ({appointment['time_slot']})
• Brief Reason: {reason}
• Payment Transaction ID: {payment_id}
• Payment Method: {pay_method}
• {fee_row_label}: {amount_str}
• Payment Status: {pay_status}

Next Steps:
{instruction_text}

{doc_cta_label}:
{doc_cta_url}

Warm regards,
Dr. Apkesha Patel Clinic Desk
Phone / WhatsApp: +91 83476 75394
"""
        patient_html = f"""<!DOCTYPE html>
<html>
<body style="margin:0;padding:24px;background-color:#F8F5EE;font-family:Arial,Helvetica,sans-serif;color:#1F2937;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:620px;margin:0 auto;background:#FFFFFF;border-radius:16px;overflow:hidden;border:1px solid #E5E7EB;">
    <tr>
      <td style="background:#174C3C;padding:24px 28px;color:#FFFFFF;">
        <p style="margin:0;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:#E5E7EB;font-weight:bold;">{patient_badge}</p>
        <h2 style="margin:6px 0 0;font-size:20px;font-weight:bold;color:#FFFFFF;">{html.escape(patient_heading)}</h2>
      </td>
    </tr>
    <tr>
      <td style="padding:24px 28px;">
        <p style="margin:0 0 14px;font-size:14px;color:#374151;">{patient_intro}</p>
        <table width="100%" cellspacing="0" cellpadding="8" style="border-collapse:collapse;font-size:13px;border:1px solid #E5E7EB;">
          <tr style="background:#F9FAFB;"><td style="width:42%;font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Appointment Reference</td><td style="border-bottom:1px solid #E5E7EB;font-weight:bold;color:#174C3C;">{safe_app_id}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Consultation Type</td><td style="border-bottom:1px solid #E5E7EB;">{safe_mode}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Date &amp; Time</td><td style="border-bottom:1px solid #E5E7EB;">{safe_date} &bull; {safe_slot}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Brief Reason</td><td style="border-bottom:1px solid #E5E7EB;">{safe_reason}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Payment Transaction ID</td><td style="border-bottom:1px solid #E5E7EB;font-family:monospace;">{safe_txn}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">Payment Method</td><td style="border-bottom:1px solid #E5E7EB;">{safe_method}</td></tr>
          <tr style="background:#F9FAFB;"><td style="font-weight:bold;color:#4B5563;border-bottom:1px solid #E5E7EB;">{fee_row_label}</td><td style="border-bottom:1px solid #E5E7EB;font-weight:bold;color:#174C3C;">{amount_str}</td></tr>
          <tr><td style="font-weight:bold;color:#4B5563;">Payment Status</td><td style="font-weight:bold;color:#047857;">{safe_pay_status}</td></tr>
        </table>
        <div style="margin:18px 0;padding:14px 16px;background:#FAF8F1;border-left:4px solid #174C3C;border-radius:8px;font-size:13px;color:#374151;">
          <strong>Important Instructions:</strong><br/>{html.escape(instruction_text) if is_online else f"Please arrive 10 minutes prior at <strong>{safe_addr}</strong>."}
        </div>
        <p style="margin:18px 0 0;">
          <a href="{html.escape(doc_cta_url)}" style="display:inline-block;background:#174C3C;color:#FFFFFF;text-decoration:none;padding:12px 22px;border-radius:10px;font-weight:bold;font-size:13px;">{html.escape(doc_cta_label)}</a>
        </p>
        <p style="margin:20px 0 0;font-size:12px;color:#6B7280;">Dr. Apkesha Patel Clinic Desk &bull; +91 83476 75394 &bull; Lunawada, Mahisagar, Gujarat</p>
      </td>
    </tr>
  </table>
</body>
</html>"""
        result["patient_sent"] = _dispatch_email(
            patient_email, patient_subject, patient_body, app_id, "PATIENT_CONFIRMATION",
            html_body=patient_html, pdf_attachment=pdf_attachment
        )
    elif patient_email:
        result["patient_sent"] = True

    return result


def _dispatch_email(recipient, subject, body, app_id, email_type, html_body=None, pdf_attachment=None):
    smtp_host = (os.environ.get("SMTP_HOST") or "").strip()
    smtp_port = int(os.environ.get("SMTP_PORT", 587))
    smtp_user = (os.environ.get("SMTP_USER") or "").strip()
    smtp_password = (os.environ.get("SMTP_PASSWORD") or "").strip()
    smtp_from = (os.environ.get("SMTP_FROM") or smtp_user or "apexapatel316@gmail.com").strip()

    if not (smtp_host and smtp_user and smtp_password):
        db.log_email(app_id, recipient, email_type, subject, "SKIPPED", "SMTP credentials not configured")
        return False

    try:
        alt_part = MIMEMultipart("alternative")
        alt_part.attach(MIMEText(body, "plain", "utf-8"))
        if html_body:
            alt_part.attach(MIMEText(html_body, "html", "utf-8"))

        if pdf_attachment:
            fname, pdf_bytes = pdf_attachment
            msg = MIMEMultipart("mixed")
            msg.attach(alt_part)
            att = MIMEApplication(pdf_bytes, _subtype="pdf")
            att.add_header("Content-Disposition", "attachment", filename=fname)
            msg.attach(att)
        else:
            msg = alt_part

        msg["From"] = smtp_from
        msg["To"] = recipient
        msg["Subject"] = subject

        envelope_from = parseaddr(smtp_from)[1] or smtp_user
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=10)
        else:
            server = smtplib.SMTP(smtp_host, smtp_port, timeout=10)
            server.starttls()
        server.login(smtp_user, smtp_password)
        server.sendmail(envelope_from, [recipient], msg.as_string())
        server.quit()
        db.log_email(app_id, recipient, email_type, subject, "SENT", None)
        return True
    except Exception as e:
        db.log_email(app_id, recipient, email_type, subject, "FAILED", str(e))
        return False


# ============================================================
# PDF RECEIPT & INVOICE GENERATION (PRIVACY PROTECTED)
# ============================================================
def _authorize_patient_or_doctor(clean_id):
    if is_doctor_authenticated():
        app_row = db.get_appointment(clean_id)
        if not app_row:
            return None, (jsonify({"success": False, "error": "Appointment not found"}), 404)
        return app_row, None
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "patient_receipt_lookup", max_requests=30, window_seconds=60):
        return None, (jsonify({"success": False, "error": "Too many receipt requests. Please wait a moment."}), 429)
    phone = request.args.get("phone")
    if not phone:
        return None, (jsonify({"success": False, "error": "Doctor authentication or patient phone verification required"}), 401)
    app_row = db.get_patient_appointment(clean_id, phone)
    if not app_row:
        return None, (jsonify({"success": False, "error": "Appointment not found or mobile number verification failed"}), 403)
    return app_row, None


def generate_pdf_receipt(appointment, payment, settings):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    badge_style = ParagraphStyle('Badge', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10, textColor=colors.HexColor('#174C3C'), alignment=2)
    cell_label = ParagraphStyle('CellLabel', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor('#4B5563'))
    cell_val = ParagraphStyle('CellVal', parent=styles['Normal'], fontName='Helvetica', fontSize=9, textColor=colors.HexColor('#111827'))
    disclaimer_style = ParagraphStyle('Disclaimer', parent=styles['Normal'], fontName='Helvetica', fontSize=8, textColor=colors.HexColor('#6B7280'), leading=11)

    story = []
    doctor_name = settings.get("doctor_name", "Dr. Apkesha Patel")
    degree = settings.get("degree", "BAMS – Bachelor of Ayurvedic Medicine and Surgery")
    clinic_title = settings.get("title", "AYUSH Medical Officer, Govt. PHC Gujarat")
    clinic_addr = settings.get("clinic_address", "Lunawada, Mahisagar, Gujarat 389230")
    clinic_phone = settings.get("phone", "+91 83476 75394")
    clinic_email = settings.get("email", "apexapatel316@gmail.com")

    receipt_no = payment.get("receipt_number") or f"RCP-{db.now_ist().strftime('%Y%m')}-{appointment['id'].replace('AP-', '')}"
    txn_ref = appointment.get("transaction_id") or payment.get("transaction_ref") or payment.get("payment_id") or "TXN-VERIFIED"
    payment_date_str = _format_ist_timestamp(payment.get("verified_at") or payment.get("created_at") or appointment.get("updated_at"))
    pay_status_str = appointment.get("payment_status") or payment.get("status") or "Successful"

    header_table = Table([
        [
            Paragraph(f"<b>{html.escape(str(doctor_name))}</b><br/><font size='8'>{html.escape(str(degree))}</font><br/><font size='8'>{html.escape(str(clinic_title))}</font><br/><font size='8'>{html.escape(str(clinic_addr))} | Tel: {html.escape(str(clinic_phone))}</font>", styles['Normal']),
            Paragraph(f"<b>CONSULTATION PAYMENT RECEIPT</b><br/><font color='#174C3C'><b>STATUS: {html.escape(str(pay_status_str).upper())} &amp; CONFIRMED</b></font><br/>Receipt No: <b>{html.escape(str(receipt_no))}</b><br/>Payment Date: {html.escape(str(payment_date_str))}", badge_style)
        ]
    ], colWidths=[3.8 * inch, 3.4 * inch])
    header_table.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]))
    story.append(header_table)
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#174C3C'), spaceBefore=4, spaceAfter=12))

    raw_reason = str(appointment.get("reason_for_consultation") or appointment.get("notes") or "General Ayurvedic Consultation")
    clean_reason = html.escape(raw_reason)

    grid_data = [
        [Paragraph("<b>PATIENT INFORMATION</b>", cell_label), Paragraph("<b>CONSULTATION DETAILS</b>", cell_label)],
        [
            Paragraph(f"<b>Name:</b> {html.escape(str(appointment['patient_name']))}<br/><b>Mobile:</b> {html.escape(str(appointment['phone']))}<br/><b>Email:</b> {html.escape(str(appointment.get('email') or 'Not provided'))}", cell_val),
            Paragraph(f"<b>Appointment Ref:</b> {html.escape(str(appointment['id']))}<br/><b>Consultation Mode:</b> {html.escape(str(appointment['consultation_mode']))}<br/><b>Date &amp; Time:</b> {html.escape(str(appointment['appointment_date']))} ({html.escape(str(appointment['time_slot']))})", cell_val)
        ],
        [Paragraph("<b>CONSULTATION NOTES</b>", cell_label), Paragraph("<b>PAYMENT TRANSACTION DETAILS</b>", cell_label)],
        [
            Paragraph(f"{clean_reason}", cell_val),
            Paragraph(f"<b>Transaction ID:</b> {html.escape(str(txn_ref))}<br/><b>Payment Method:</b> {html.escape(str(appointment.get('payment_method', 'Razorpay Online')))}<br/><b>Payment Date:</b> {html.escape(str(payment_date_str))}<br/><b>Payment Status:</b> {html.escape(str(pay_status_str))}", cell_val)
        ]
    ]

    meta_table = Table(grid_data, colWidths=[3.6 * inch, 3.6 * inch])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F3F4F6')),
        ('BACKGROUND', (0, 2), (-1, 2), colors.HexColor('#F3F4F6')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E7EB')),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 12))

    fee = float(appointment.get('fee', 600.0 if 'online' in str(appointment['consultation_mode']).lower() else 500.0))
    items_data = [
        [Paragraph("<b>SERVICE DESCRIPTION</b>", cell_label), Paragraph("<b>TYPE</b>", cell_label), Paragraph("<b>FEE (INR)</b>", cell_label), Paragraph("<b>AMOUNT PAID</b>", cell_label)],
        [Paragraph(f"Ayurvedic Doctor Consultation<br/><font size='7' color='#6B7280'>Physician: {html.escape(str(doctor_name))} (BAMS)</font>", cell_val), Paragraph(f"{html.escape(str(appointment['consultation_mode']))}", cell_val), Paragraph(f"Rs. {fee:.2f}", cell_val), Paragraph(f"<b>Rs. {fee:.2f}</b>", cell_val)],
        [Paragraph("<b>TOTAL AMOUNT PAID:</b>", ParagraphStyle('TotL', parent=cell_label, alignment=2)), Paragraph("", cell_label), Paragraph("", cell_label), Paragraph(f"<b>Rs. {fee:.2f}</b>", ParagraphStyle('TotV', parent=cell_val, fontName='Helvetica-Bold', fontSize=10, textColor=colors.HexColor('#174C3C')))]
    ]

    items_table = Table(items_data, colWidths=[3.0 * inch, 2.0 * inch, 1.1 * inch, 1.1 * inch])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#174C3C')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E7EB')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('SPAN', (0, 2), (2, 2)),
        ('BACKGROUND', (0, 2), (-1, 2), colors.HexColor('#F9FAFB')),
    ]))
    story.append(items_table)
    story.append(Spacer(1, 14))

    is_online = 'online' in str(appointment['consultation_mode']).lower()
    instructions = (
        "<b>Instructions for Online Video Consultation:</b><br/>"
        "• The consultation link (Google Meet / WhatsApp Video Call) will be sent to your registered mobile number 15 minutes before your time slot.<br/>"
        "• Please ensure stable internet and keep previous prescriptions/reports ready."
        if is_online else
        f"<b>Instructions for In-Person Clinic Consultation:</b><br/>"
        f"• Please arrive at the clinic 10 minutes prior to your scheduled time slot: <b>{html.escape(str(clinic_addr))}</b>.<br/>"
        "• Please carry your physical medical files and lab reports."
    )
    instr_table = Table([[Paragraph(instructions, cell_val)]], colWidths=[7.2 * inch])
    instr_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FAF8F1')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#B89A5A')),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    story.append(instr_table)
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Official digital receipt issued by {doctor_name} clinic desk. For queries: {clinic_phone} | {clinic_email}.", disclaimer_style))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


@app.route("/api/payments/<app_id>/receipt.pdf", methods=["GET"])
def api_payment_receipt_pdf(app_id):
    clean_id = str(app_id).strip()
    appointment, err = _authorize_patient_or_doctor(clean_id)
    if err:
        return err

    is_paid = (appointment.get("payment_status") or "").lower() in ("successful", "paid", "success")
    is_confirmed_or_done = (appointment.get("status") or "").lower() in ("confirmed", "completed")
    if not (is_paid and is_confirmed_or_done):
        return jsonify({
            "success": False,
            "error": "Payment receipt is only generated for verified paid consultations."
        }), 400

    payments = db.get_payments_for_appointment(clean_id)
    payment = payments[0] if payments else {
        "payment_id": appointment.get("transaction_id", f"TXN-{clean_id}"),
        "receipt_number": f"RCP-{db.now_ist().strftime('%Y%m')}-{clean_id.replace('AP-', '')}"
    }
    settings = db.get_settings()

    pdf_bytes = generate_pdf_receipt(appointment, payment, settings)
    response = make_response(pdf_bytes)
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = f"inline; filename=Receipt_{clean_id}.pdf"
    return response


@app.route("/api/payments/<app_id>/receipt", methods=["GET"])
def api_payment_receipt_json(app_id):
    clean_id = str(app_id).strip()
    appointment, err = _authorize_patient_or_doctor(clean_id)
    if err:
        return err
    payments = db.get_payments_for_appointment(clean_id)
    settings = db.get_settings()
    return jsonify({
        "success": True,
        "doctor": {"doctor_name": settings.get("doctor_name"), "clinic_address": settings.get("clinic_address"), "phone": settings.get("phone")},
        "appointment": appointment if is_doctor_authenticated() else _redact_intake_for_public(appointment),
        "payment": payments[0] if payments else None
    })


@app.route("/api/payments/<app_id>/invoice", methods=["GET"])
def api_payment_invoice_html(app_id):
    clean_id = str(app_id).replace(" ", "").strip()
    appointment, err = _authorize_patient_or_doctor(clean_id)
    if err:
        return err

    payments = db.get_payments_for_appointment(clean_id)
    latest_pay = payments[0] if payments else {
        "id": f"PAY-{clean_id.replace('AP-', '')}",
        "receipt_number": f"RCP-{clean_id.replace('AP-', '')}",
        "amount": appointment["fee"],
        "payment_method": appointment.get("payment_method") or "Pending",
        "transaction_ref": appointment.get("transaction_id") or "Pending",
        "created_at": appointment["created_at"]
    }
    settings = db.get_settings()

    psl = (appointment.get("payment_status") or "").lower()
    stl = (appointment.get("status") or "").lower()

    if "refund" in stl or "refund" in psl:
        badge_text, badge_color = "CANCELLED & 100% REFUNDED", "#DC2626"
    elif psl in ("paid", "successful", "success"):
        badge_text, badge_color = "PAID & CONFIRMED", "#174C3C"
    elif psl == "pay_at_clinic" or "clinic" in psl:
        badge_text, badge_color = "IN-PERSON (PAY AT CLINIC)", "#174C3C"
    elif "fail" in stl or psl == "failed":
        badge_text, badge_color = "PAYMENT FAILED", "#DC2626"
    else:
        badge_text, badge_color = "PAYMENT PENDING", "#B89A5A"

    html_template = """<!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <title>Consultation Receipt - {{ appointment.id }} | Dr. Apkesha Patel</title>
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <link rel="preconnect" href="https://fonts.googleapis.com">
      <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
      <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
      <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: 'Inter', sans-serif; background: #FAF8F1; color: #26332D; padding: 30px 15px; display: flex; justify-content: center; }
        .invoice-card { width: 100%; max-width: 680px; background: #FFF; border-radius: 20px; box-shadow: 0 10px 40px rgba(23,76,60,.08); border: 1px solid #EDE5D5; overflow: hidden; }
        .header { background: #174C3C; color: #FAF8F1; padding: 28px; position: relative; }
        .header h1 { font-family: 'Playfair Display', serif; font-size: 24px; font-weight: 700; }
        .header p { font-size: 12px; opacity: .9; margin-top: 4px; line-height: 1.4; }
        .badge { display: inline-block; margin-bottom: 10px; font-size: 11px; font-weight: 700; padding: 5px 12px; border-radius: 999px; text-transform: uppercase; letter-spacing: .8px; }
        .content { padding: 28px; }
        .meta-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; padding-bottom: 18px; border-bottom: 1px dashed #EDE5D5; font-size: 12px; }
        .meta-block strong { display: block; font-size: 10px; text-transform: uppercase; letter-spacing: 1px; color: #78716C; margin-bottom: 4px; }
        table { width: 100%; border-collapse: collapse; font-size: 13px; margin: 22px 0; }
        th { text-align: left; padding: 10px; background: #FAF8F1; color: #174C3C; font-size: 11px; text-transform: uppercase; }
        td { padding: 12px 10px; border-bottom: 1px solid #F5F5F4; }
        .total-row td { font-weight: 700; font-size: 16px; color: #174C3C; border-top: 2px solid #EDE5D5; border-bottom: none; }
        .notice { background: #FAF8F1; border-left: 4px solid #174C3C; padding: 14px 18px; border-radius: 8px; font-size: 11px; line-height: 1.5; color: #44403C; }
        .actions { padding: 20px 28px; background: #FAF8F1; display: flex; justify-content: space-between; gap: 12px; border-top: 1px solid #EDE5D5; }
        .btn-print { background: #174C3C; color: #FFF; border: none; padding: 11px 22px; border-radius: 10px; font-size: 13px; font-weight: 600; cursor: pointer; }
        .btn-back { color: #174C3C; border: 1px solid #174C3C; padding: 10px 18px; border-radius: 10px; font-size: 13px; font-weight: 600; text-decoration: none; }
        @media print { body { background: #FFF; padding: 0; } .actions { display: none; } }
      </style>
    </head>
    <body>
      <div class="invoice-card">
        <div class="header">
          <div class="badge" style="background: {{ badge_color }}; color: #FFF;">{{ badge_text }}</div>
          <h1>{{ doctor.doctor_name }}</h1>
          <p>{{ doctor.degree }} • {{ doctor.title }}</p>
          <p>Clinic: {{ doctor.clinic_address }} | Phone: {{ doctor.phone }}</p>
        </div>
        <div class="content">
          <div class="meta-grid">
            <div class="meta-block"><strong>Receipt No.</strong><span>{{ payment.receipt_number }}</span></div>
            <div class="meta-block"><strong>Appointment Ref</strong><span style="font-family:monospace;font-weight:700">{{ appointment.id }}</span></div>
            <div class="meta-block"><strong>Patient</strong><span style="font-weight:600">{{ appointment.patient_name }}</span><br><span>{{ appointment.phone }}</span>{% if appointment.email %}<br><span>{{ appointment.email }}</span>{% endif %}</div>
            <div class="meta-block"><strong>Scheduled Slot</strong><span style="font-weight:600">{{ appointment.appointment_date }}</span><br><span>{{ appointment.time_slot }}</span><br><span style="color:#174C3C;font-weight:600">{{ appointment.consultation_mode }}</span></div>
          </div>
          <table>
            <thead><tr><th>Description</th><th>Category</th><th style="text-align:right">Amount (INR)</th></tr></thead>
            <tbody>
              <tr><td><strong>Ayurvedic Medical Consultation</strong></td><td>{{ appointment.health_concern | capitalize }}</td><td style="text-align:right">₹{{ "%.2f"|format(appointment.fee) }}</td></tr>
              <tr class="total-row"><td colspan="2">Total</td><td style="text-align:right">₹{{ "%.2f"|format(appointment.fee) }}</td></tr>
            </tbody>
          </table>
          <div class="notice">Please keep your previous medical reports ready at the time of consultation. For online consultations, the video link is shared 15 minutes before the slot.</div>
        </div>
        <div class="actions">
          <a href="/book-appointment" class="btn-back">Back to Website</a>
          <button onclick="window.print()" class="btn-print">Print / Save PDF</button>
        </div>
      </div>
    </body>
    </html>"""
    return render_template_string(html_template, appointment=appointment, payment=latest_pay, doctor=settings, badge_text=badge_text, badge_color=badge_color)


# ============================================================
# API: CONTACT ENQUIRIES & ASSESSMENTS
# ============================================================
@app.route("/api/contact", methods=["GET", "POST"])
def api_contact():
    ip = get_client_ip()
    if request.method == "POST":
        if not security_limiter.check_rate(ip, "post_contact_flood", max_requests=30, window_seconds=60):
            return jsonify({"success": False, "error": "Too many inquiry attempts. Please wait a minute or reach us on WhatsApp."}), 429

        data = request.get_json(silent=True) or {}
        name = sanitize_text(data.get("name"), 100)
        phone = sanitize_text(data.get("phone"), 30)
        email = sanitize_text(data.get("email"), 100)
        subject = sanitize_text(data.get("subject", "Website Enquiry"), 150)
        message = sanitize_text(data.get("message"), 2000)

        if not name or len(name) < 2 or not phone or not message or len(message) < 5:
            return jsonify({"success": False, "error": "Please provide your name, 10-digit mobile number, and message (minimum 5 characters)."}), 400
        valid_phone = validate_indian_phone(phone)
        if not valid_phone:
            return jsonify({"success": False, "error": "Please enter a valid 10-digit Indian mobile number (starting with 6-9)."}), 400
        if email and not validate_email(email):
            return jsonify({"success": False, "error": "Please enter a valid email address."}), 400

        if not security_limiter.check_rate(ip, "post_contact", max_requests=8, window_seconds=60):
            return jsonify({"success": False, "error": "Too many inquiry submissions. Please wait a minute before sending another message."}), 429

        cid = db.create_contact(name, f"+91 {valid_phone}", email, subject, message)
        doc_email = db.get_settings().get("email", "apexapatel316@gmail.com")
        c_subj = f"Website Enquiry ({cid}): {subject}"
        c_body = f"""New Website Contact Enquiry

Reference: {cid}
Name: {name}
Phone: +91 {valid_phone}
Email: {email or 'Not provided'}
Subject: {subject}

Message:
{message}
"""
        _dispatch_email(doc_email, c_subj, c_body, str(cid), "CONTACT_ENQUIRY")
        return jsonify({"success": True, "message": "Thank you! Your message has been received.", "contact_id": cid}), 201

    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    contacts = db.get_contacts()
    return jsonify({"success": True, "count": len(contacts), "contacts": contacts})


# ============================================================
# API: VERIFIED PATIENT FEEDBACK / TESTIMONIALS
# ============================================================
@app.route("/api/testimonials", methods=["GET", "POST"])
def api_testimonials():
    if request.method == "GET":
        items = [
            it for it in db.get_approved_testimonials(limit=12)
            if not contains_banned_feedback_words(it.get("message"))
            and not contains_banned_feedback_words(it.get("display_name"))
        ]
        resp = jsonify({"success": True, "count": len(items), "testimonials": items})
        resp.headers["Cache-Control"] = "no-store"
        return resp

    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "post_testimonial", max_requests=6, window_seconds=60):
        return jsonify({"success": False, "error": "Too many feedback submissions. Please wait a minute before trying again."}), 429

    data = request.get_json(silent=True) or {}
    patient_name = sanitize_text(data.get("patient_name"), 80)
    phone = sanitize_text(data.get("phone"), 30)
    consultation_type = sanitize_text(data.get("consultation_type"), 80)
    health_focus = sanitize_text(data.get("health_focus"), 100)
    message = sanitize_text(data.get("message"), 600)
    consent_given = bool(data.get("consent_given"))
    show_name = bool(data.get("show_name"))
    raw_rating = data.get("rating")

    if not patient_name or len(patient_name) < 1:
        return jsonify({"success": False, "error": "Please enter your name or initials."}), 400
    if not consultation_type:
        consultation_type = "Online Video Consultation"
    if not health_focus:
        health_focus = "General Ayurvedic Wellness"
    if not message or len(message) < 1:
        return jsonify({"success": False, "error": "Please share your consultation feedback before submitting."}), 400
    if contains_banned_feedback_words(message) or contains_banned_feedback_words(patient_name):
        return jsonify({
            "success": False,
            "error": "Your feedback contains restricted or inappropriate words and cannot be published. Please use respectful language."
        }), 400
    if not consent_given:
        return jsonify({"success": False, "error": "Please confirm permission before publishing your feedback."}), 400

    clean_phone = ""
    if phone:
        valid_phone = validate_indian_phone(phone)
        if not valid_phone:
            return jsonify({"success": False, "error": "Please enter a valid 10-digit Indian mobile number, or leave it blank."}), 400
        clean_phone = f"+91 {valid_phone}"

    rating_val = None
    if raw_rating not in (None, "", 0, "0"):
        try:
            rating_val = int(raw_rating)
            if rating_val < 1 or rating_val > 5:
                return jsonify({"success": False, "error": "Rating must be between 1 and 5 stars."}), 400
        except (TypeError, ValueError):
            return jsonify({"success": False, "error": "Invalid rating value."}), 400

    tid = db.create_testimonial(
        patient_name=patient_name,
        phone=clean_phone,
        consultation_type=consultation_type,
        health_focus=health_focus,
        rating=rating_val,
        message=message,
        consent_given=True,
        status="APPROVED",
        show_name=show_name,
    )

    doc_email = db.get_settings().get("email", "apexapatel316@gmail.com")
    t_subj = f"New Patient Feedback Published (#{tid}) - {patient_name}"
    t_body = f"""New Patient Feedback Submitted on Ayurveda Apeksha

Feedback ID: #{tid}
Patient Name / Display: {patient_name} ({'Shown publicly' if show_name else 'Hidden as Verified Patient'})
Mobile (private for verification): {clean_phone or 'Not provided'}
Consultation Mode: {consultation_type}
Health Focus: {health_focus}
Rating: {f'{rating_val}/5' if rating_val else 'Not rated'}
Consent Confirmed: Yes

Feedback:
{message}

Log in to the Doctor Portal (/admin -> Reviews tab) anytime to hide or manage reviews.
"""
    _dispatch_email(doc_email, t_subj, t_body, f"FB-{tid}", "NEW_TESTIMONIAL")
    return jsonify({
        "success": True,
        "testimonial_id": tid,
        "status": "APPROVED",
        "testimonial": {
            "id": tid,
            "display_name": patient_name if show_name else None,
            "show_name": 1 if show_name else 0,
            "consultation_type": consultation_type,
            "health_focus": health_focus,
            "rating": rating_val,
            "message": message,
            "approved_at": db.now_ist().strftime("%Y-%m-%d %H:%M:%S"),
        },
        "message": "Thank you! Your feedback has been published under Trusted by Our Patients."
    }), 201


@app.route("/api/admin/testimonials", methods=["GET"])
def api_admin_testimonials():
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    items = db.get_all_testimonials(limit=200)
    pending_count = sum(1 for item in items if (item.get("status") or "").upper() == "PENDING")
    return jsonify({"success": True, "count": len(items), "pending_count": pending_count, "testimonials": items})


@app.route("/api/admin/testimonials/<int:tid>", methods=["PATCH", "DELETE"])
def api_admin_testimonial_detail(tid):
    if not is_doctor_authenticated():
        return jsonify({"success": False, "error": "Doctor authentication required"}), 401
    if request.method == "DELETE":
        ok = db.delete_testimonial(tid)
        if not ok:
            return jsonify({"success": False, "error": "Feedback record not found."}), 404
        return jsonify({"success": True, "deleted": True})

    data = request.get_json(silent=True) or {}
    new_status = sanitize_text(data.get("status"), 20).upper()
    if new_status not in ("PENDING", "APPROVED", "REJECTED"):
        return jsonify({"success": False, "error": "Status must be APPROVED, PENDING, or REJECTED."}), 400
    updated = db.update_testimonial_status(tid, new_status)
    if not updated:
        return jsonify({"success": False, "error": "Feedback record not found."}), 404
    return jsonify({"success": True, "testimonial": updated})


@app.route("/api/assessments", methods=["POST"])
def api_save_assessment():
    ip = get_client_ip()
    if not security_limiter.check_rate(ip, "post_assessment", max_requests=15, window_seconds=60):
        return jsonify({"success": False, "error": "Too many assessment submissions. Please wait a moment."}), 429
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"success": False, "error": "Invalid JSON body."}), 400
    a_type = sanitize_text(data.get("type", "prakriti"), 50)
    phone = sanitize_text(data.get("phone", ""), 30)
    name = sanitize_text(data.get("name", ""), 100)
    results = data.get("results", {})
    if not isinstance(results, dict) or len(json.dumps(results)) > 16384:
        return jsonify({"success": False, "error": "Invalid or oversized assessment payload."}), 400
    aid = f"ASM-{secrets.token_hex(4).upper()}"
    db.save_assessment(aid, phone, name, a_type, results)
    return jsonify({"success": True, "assessment_id": aid})


@app.errorhandler(500)
def handle_api_500(err):
    if request.path.startswith("/api/"):
        try:
            diag = db.get_env_diagnostics()
        except Exception:
            diag = {}
        if diag.get("supabase_direct_ipv6_host"):
            msg = "Database connection failed: Supabase Direct URL (db.*.supabase.co:5432) is IPv6-only and unreachable from Vercel. Switch DATABASE_URL to Supabase Session Pooler (*.pooler.supabase.com:5432)."
        elif diag.get("database_placeholder_detected"):
            msg = "Database connection failed: Replace [YOUR-DATABASE-PASSWORD] placeholder inside DATABASE_URL with your real database password."
        else:
            msg = "Server database connection error. Please verify DATABASE_URL and environment variables in Vercel."
        return jsonify({"success": False, "error": msg}), 500
    return "Internal Server Error", 500


@app.errorhandler(Exception)
def handle_api_exception(err):
    from werkzeug.exceptions import HTTPException
    if isinstance(err, HTTPException):
        if request.path.startswith("/api/"):
            return jsonify({"success": False, "error": err.description}), err.code
        return err
    if request.path.startswith("/api/"):
        try:
            diag = db.get_env_diagnostics()
        except Exception:
            diag = {}
        if diag.get("supabase_direct_ipv6_host"):
            msg = "Database connection failed: Supabase Direct URL (db.*.supabase.co:5432) is IPv6-only and unreachable from Vercel. Switch DATABASE_URL to Supabase Session Pooler (*.pooler.supabase.com:5432)."
        elif diag.get("database_placeholder_detected"):
            msg = "Database connection failed: Replace [YOUR-DATABASE-PASSWORD] placeholder inside DATABASE_URL with your real database password."
        else:
            msg = f"Server error ({type(err).__name__}). Check database connection settings."
        return jsonify({"success": False, "error": msg}), 500
    raise err


# ============================================================
# RUN SERVER
# ============================================================
PORT = int(os.environ.get("PORT", 8000))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print("=" * 65)
    print("Dr. Apkesha Patel | Ayurvedic Healthcare Server")
    print(f"Local URL:    http://localhost:{port}")
    print(f"Admin Portal: http://localhost:{port}/admin")
    print(f"Storage:      {db.get_storage_info()}")
    print("=" * 65)
    try:
        from waitress import serve
        serve(app, host="0.0.0.0", port=port, threads=6)
    except ImportError:
        app.run(host="0.0.0.0", port=port, debug=False)
