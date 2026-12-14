-- ============================================================
-- Dr. Apkesha Patel | Ayurvedic Healthcare Platform
-- PostgreSQL / Supabase Migration Schema
-- Safe to run multiple times (idempotent CREATE IF NOT EXISTS)
-- ============================================================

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
    reason_for_consultation TEXT,
    fee DOUBLE PRECISION NOT NULL,
    status TEXT DEFAULT 'Pending Payment',
    payment_status TEXT DEFAULT 'Created',
    payment_method TEXT,
    transaction_id TEXT,
    order_id TEXT,
    razorpay_payment_id TEXT,
    razorpay_signature TEXT,
    refund_id TEXT,
    refund_amount DOUBLE PRECISION,
    refund_status TEXT,
    refund_reason TEXT,
    assessment_data TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_appointments_date_mode ON appointments(appointment_date, consultation_mode);
CREATE INDEX IF NOT EXISTS idx_appointments_phone ON appointments(phone);
CREATE INDEX IF NOT EXISTS idx_appointments_status ON appointments(status);

CREATE TABLE IF NOT EXISTS payments (
    id TEXT PRIMARY KEY,
    appointment_id TEXT NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    amount DOUBLE PRECISION NOT NULL,
    currency TEXT DEFAULT 'INR',
    payment_method TEXT NOT NULL,
    provider TEXT DEFAULT 'Razorpay',
    status TEXT NOT NULL,
    transaction_ref TEXT,
    order_id TEXT,
    payment_id TEXT,
    signature TEXT,
    error_code TEXT,
    error_description TEXT,
    payer_details TEXT,
    receipt_number TEXT UNIQUE,
    verified_at DOUBLE PRECISION,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_payments_appointment ON payments(appointment_id);
CREATE INDEX IF NOT EXISTS idx_payments_status ON payments(status);

CREATE TABLE IF NOT EXISTS refunds (
    id TEXT PRIMARY KEY,
    appointment_id TEXT NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    payment_id TEXT,
    amount DOUBLE PRECISION NOT NULL,
    reason TEXT,
    status TEXT DEFAULT 'PROCESSED',
    transaction_ref TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS doctor_slots (
    id TEXT PRIMARY KEY,
    slot_date TEXT NOT NULL,
    mode TEXT NOT NULL,
    time_slot TEXT NOT NULL,
    is_available INTEGER DEFAULT 1,
    booked_appointment_id TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(slot_date, mode, time_slot)
);

CREATE TABLE IF NOT EXISTS slot_reservations (
    id TEXT PRIMARY KEY,
    slot_date TEXT NOT NULL,
    mode TEXT NOT NULL,
    time_slot TEXT NOT NULL,
    appointment_id TEXT NOT NULL,
    session_token TEXT,
    expires_at DOUBLE PRECISION NOT NULL,
    created_at DOUBLE PRECISION NOT NULL,
    UNIQUE(slot_date, mode, time_slot)
);

CREATE TABLE IF NOT EXISTS blocked_dates (
    id TEXT PRIMARY KEY,
    blocked_date TEXT NOT NULL,
    mode TEXT NOT NULL DEFAULT 'all',
    reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(blocked_date, mode)
);

CREATE TABLE IF NOT EXISTS webhook_events (
    id TEXT PRIMARY KEY,
    event_id TEXT UNIQUE,
    event_type TEXT NOT NULL,
    payload TEXT NOT NULL,
    status TEXT DEFAULT 'PROCESSED',
    processed_at DOUBLE PRECISION NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS email_logs (
    id SERIAL PRIMARY KEY,
    appointment_id TEXT NOT NULL,
    recipient TEXT NOT NULL,
    email_type TEXT NOT NULL,
    subject TEXT NOT NULL,
    status TEXT NOT NULL,
    error_message TEXT,
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS doctor_users (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL,
    name TEXT NOT NULL,
    role TEXT DEFAULT 'doctor',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS doctor_sessions (
    token TEXT PRIMARY KEY,
    username TEXT NOT NULL,
    created_at DOUBLE PRECISION NOT NULL,
    expires_at DOUBLE PRECISION NOT NULL
);

CREATE TABLE IF NOT EXISTS contacts (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT,
    subject TEXT,
    message TEXT NOT NULL,
    status TEXT DEFAULT 'NEW',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS assessments (
    id TEXT PRIMARY KEY,
    patient_phone TEXT,
    patient_name TEXT,
    assessment_type TEXT NOT NULL,
    results_json TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_reservations_expires ON slot_reservations(expires_at);
CREATE INDEX IF NOT EXISTS idx_sessions_expires ON doctor_sessions(expires_at);
CREATE INDEX IF NOT EXISTS idx_email_logs_lookup ON email_logs(appointment_id, email_type);

-- ============================================================
-- Supabase Row Level Security (RLS) Hardening
-- All client access goes through Flask server-side APIs using the
-- database connection string. Enable RLS with no public anon policies
-- so direct PostgREST/anon access cannot read patient PII.
-- ============================================================
ALTER TABLE appointments ENABLE ROW LEVEL SECURITY;
ALTER TABLE payments ENABLE ROW LEVEL SECURITY;
ALTER TABLE refunds ENABLE ROW LEVEL SECURITY;
ALTER TABLE doctor_slots ENABLE ROW LEVEL SECURITY;
ALTER TABLE slot_reservations ENABLE ROW LEVEL SECURITY;
ALTER TABLE blocked_dates ENABLE ROW LEVEL SECURITY;
ALTER TABLE contacts ENABLE ROW LEVEL SECURITY;
ALTER TABLE assessments ENABLE ROW LEVEL SECURITY;
ALTER TABLE doctor_users ENABLE ROW LEVEL SECURITY;
ALTER TABLE doctor_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE email_logs ENABLE ROW LEVEL SECURITY;
ALTER TABLE webhook_events ENABLE ROW LEVEL SECURITY;
ALTER TABLE settings ENABLE ROW LEVEL SECURITY;
