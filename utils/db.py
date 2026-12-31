"""SQLite database layer for Medicine Waste Reduction & Donation Platform (v2)."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timedelta
import json
from pathlib import Path
import secrets
from typing import Any

import bcrypt
import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "medloop_v2.db"

MASTER_ADMIN_EMAIL = "arwin.racha@gmail.com"
ADMIN_ROLES = ("admin", "master_admin")
ALL_ROLES = ("user", "driver", "admin", "master_admin")


def get_connection() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))
    except Exception:
        return False


def _migrate_users_table_for_master_admin(conn: sqlite3.Connection) -> None:
    """Upgrade existing users table CHECK constraint to allow master_admin."""
    row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'users'"
    ).fetchone()
    if not row or not row["sql"] or "master_admin" in row["sql"]:
        return

    conn.execute("PRAGMA foreign_keys = OFF;")
    try:
        with conn:
            conn.execute(
                """
                CREATE TABLE users_new (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    role TEXT NOT NULL CHECK (role IN ('user', 'driver', 'admin', 'master_admin'))
                );
                """
            )
            conn.execute(
                "INSERT INTO users_new (id, name, email, password_hash, role) "
                "SELECT id, name, email, password_hash, role FROM users"
            )
            conn.execute("DROP TABLE users")
            conn.execute("ALTER TABLE users_new RENAME TO users")
    finally:
        conn.execute("PRAGMA foreign_keys = ON;")


def _ensure_master_admin(conn: sqlite3.Connection) -> None:
    """Create or sync the master_admin account using st.secrets['MASTER_ADMIN_PASSWORD']."""
    try:
        master_pw = st.secrets.get("MASTER_ADMIN_PASSWORD")
    except Exception:
        master_pw = None

    if not master_pw or not str(master_pw).strip():
        return

    master_pw_str = str(master_pw)
    existing = conn.execute(
        "SELECT id, password_hash, role FROM users WHERE lower(email) = lower(?)",
        (MASTER_ADMIN_EMAIL,),
    ).fetchone()

    with conn:
        if existing is None:
            conn.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, 'master_admin')",
                ("Master Admin", MASTER_ADMIN_EMAIL, hash_password(master_pw_str)),
            )
        else:
            if existing["role"] != "master_admin":
                conn.execute("UPDATE users SET role = 'master_admin' WHERE id = ?", (existing["id"],))
            if not verify_password(master_pw_str, existing["password_hash"]):
                conn.execute(
                    "UPDATE users SET password_hash = ? WHERE id = ?",
                    (hash_password(master_pw_str), existing["id"]),
                )


def init_db() -> None:
    """Initialize v2 schema (users, medicines, orders, reviews, admin_requests) and seed starter data."""
    conn = get_connection()
    with conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK (role IN ('user', 'driver', 'admin', 'master_admin'))
            );

            CREATE TABLE IF NOT EXISTS medicines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                donor_id INTEGER NOT NULL,
                medicine_name TEXT NOT NULL,
                strength TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                expiry_date TEXT NOT NULL,
                city_area TEXT NOT NULL,
                front_photo TEXT,
                back_photo TEXT,
                status TEXT NOT NULL DEFAULT 'Pending review',
                created_at TEXT NOT NULL,
                FOREIGN KEY (donor_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                medicine_id INTEGER NOT NULL,
                buyer_id INTEGER NOT NULL,
                driver_id INTEGER,
                pickup_front_photo TEXT,
                pickup_back_photo TEXT,
                status TEXT NOT NULL DEFAULT 'Purchased',
                created_at TEXT NOT NULL,
                FOREIGN KEY (medicine_id) REFERENCES medicines(id) ON DELETE CASCADE,
                FOREIGN KEY (buyer_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (driver_id) REFERENCES users(id) ON DELETE SET NULL
            );

            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_type TEXT NOT NULL CHECK (target_type IN ('Medicine', 'Order')),
                target_id INTEGER NOT NULL,
                reviewer_id INTEGER NOT NULL,
                decision TEXT NOT NULL CHECK (decision IN ('Approved', 'Rejected')),
                reason TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (reviewer_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS admin_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                applicant_name TEXT NOT NULL,
                applicant_type TEXT NOT NULL CHECK (applicant_type IN ('Individual', 'Organization')),
                contact_email TEXT NOT NULL,
                reason TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending' CHECK (status IN ('Pending', 'Approved', 'Denied')),
                reviewed_by INTEGER,
                created_at TEXT NOT NULL,
                reviewed_at TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (reviewed_by) REFERENCES users(id) ON DELETE SET NULL
            );

            CREATE TABLE IF NOT EXISTS seller_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                medicine_id INTEGER NOT NULL,
                sender_id INTEGER NOT NULL,
                recipient_id INTEGER NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (medicine_id) REFERENCES medicines(id) ON DELETE CASCADE,
                FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (recipient_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS password_resets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                code_hash TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                used INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """
        )

    _migrate_users_table_for_master_admin(conn)
    _migrate_medicines_extra_photos(conn)
    _migrate_medicines_contact_fields(conn)
    _seed_if_empty(conn)
    _seed_practice_multi_seller_listings(conn)
    _ensure_master_admin(conn)
    conn.close()


def _migrate_medicines_extra_photos(conn: sqlite3.Connection) -> None:
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(medicines)").fetchall()}
    if "extra_photos" not in cols:
        with conn:
            conn.execute("ALTER TABLE medicines ADD COLUMN extra_photos TEXT")


def _migrate_medicines_contact_fields(conn: sqlite3.Connection) -> None:
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(medicines)").fetchall()}
    with conn:
        if "contact_name" not in cols:
            conn.execute("ALTER TABLE medicines ADD COLUMN contact_name TEXT")
        if "contact_email" not in cols:
            conn.execute("ALTER TABLE medicines ADD COLUMN contact_email TEXT")
        if "contact_phone" not in cols:
            conn.execute("ALTER TABLE medicines ADD COLUMN contact_phone TEXT")


def _seed_if_empty(conn: sqlite3.Connection) -> None:
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] > 0:
        return

    now_str = datetime.now().isoformat(timespec="seconds")

    # Seed default demo accounts (bcrypt hashed)
    users = [
        ("Maya Patel", "user@medloop.org", hash_password("user123"), "user"),
        ("Alex Rivera", "driver@medloop.org", hash_password("driver123"), "driver"),
        ("Sam Chen", "admin@medloop.org", hash_password("admin123"), "admin"),
        ("Jordan Lee", "buyer@medloop.org", hash_password("user123"), "user"),
    ]
    with conn:
        conn.executemany(
            "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
            users,
        )

    # Seed medicines matching mockup examples + available dashboard items
    medicines = [
        # Pending review (appear in Admin Review Queue matching mockup)
        (1, "Amoxicillin", "500 mg", 1, "08 / 2028", "Austin", None, None, "Pending review", now_str),
        (1, "Ibuprofen", "200 mg", 2, "11 / 2027", "Seattle", None, None, "Pending review", now_str),
        # Approved listings (available on Buy page & Dashboard)
        (1, "Cetirizine", "10 mg", 2, "06 / 2028", "Austin", None, None, "Approved", now_str),
        (4, "Vitamin D3", "2000 IU", 4, "03 / 2029", "Seattle", None, None, "Approved", now_str),
        (1, "Acetaminophen", "500 mg", 3, "09 / 2028", "Denver", None, None, "Approved", now_str),
        (4, "Omeprazole", "20 mg", 2, "12 / 2027", "Austin", None, None, "Approved", now_str),
        (1, "Loratadine", "10 mg", 3, "05 / 2028", "Boston", None, None, "Approved", now_str),
        # Purchased (linked to Order 1042 — Driver pickup check in progress)
        (1, "Amoxicillin", "500 mg", 1, "10 / 2028", "Austin", None, None, "Purchased", now_str),
        # Purchased (linked to Order 1043 — Ready for Driver to photograph)
        (4, "Ibuprofen", "400 mg", 1, "07 / 2028", "Denver", None, None, "Purchased", now_str),
        # Delivered (linked to Order 1041)
        (1, "Multivitamin", "60 count", 2, "01 / 2029", "Denver", None, None, "Delivered", now_str),
    ]
    with conn:
        conn.executemany(
            """
            INSERT INTO medicines
            (donor_id, medicine_name, strength, quantity, expiry_date, city_area,
             front_photo, back_photo, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            medicines,
        )

    # Seed orders including Order 1042 from the mockups
    orders = [
        (1041, 10, 4, 2, None, None, "Delivered", now_str),
        (1042, 8, 4, 2, None, None, "Pickup photos sent", now_str),
        (1043, 9, 1, 2, None, None, "Purchased", now_str),
    ]
    with conn:
        conn.executemany(
            """
            INSERT INTO orders
            (id, medicine_id, buyer_id, driver_id, pickup_front_photo, pickup_back_photo, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            orders,
        )


def _seed_practice_multi_seller_listings(conn: sqlite3.Connection) -> None:
    """Idempotently seed extra practice donor listings so each medicine has multiple sellers to test."""
    now_str = datetime.now().isoformat(timespec="seconds")

    practice_users = [
        ("Priya Nair", "priya@medloop.org", "user"),
        ("David Kim", "david@medloop.org", "user"),
    ]
    with conn:
        for name, email, role in practice_users:
            exists = conn.execute("SELECT id FROM users WHERE lower(email) = lower(?)", (email,)).fetchone()
            if exists is None:
                conn.execute(
                    "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
                    (name, email, hash_password("user123"), role),
                )

    def _uid(email: str) -> int | None:
        row = conn.execute("SELECT id FROM users WHERE lower(email) = lower(?)", (email,)).fetchone()
        return int(row["id"]) if row else None

    maya_id = _uid("user@medloop.org")
    jordan_id = _uid("buyer@medloop.org")
    priya_id = _uid("priya@medloop.org")
    david_id = _uid("david@medloop.org")

    practice_listings = [
        (maya_id, "Vitamin D3", "1000 IU", 2, "07 / 2028", "Austin", "Maya Patel", "user@medloop.org", "(512) 555-0142"),
        (priya_id, "Vitamin D3", "2000 IU", 3, "11 / 2028", "Denver", "Priya Nair", "priya@medloop.org", "(303) 555-0198"),
        (david_id, "Cetirizine", "10 mg", 1, "09 / 2028", "Boston", "David Kim", "david@medloop.org", "(617) 555-0164"),
        (priya_id, "Cetirizine", "10 mg", 3, "04 / 2029", "Seattle", "Priya Nair", "priya@medloop.org", "(206) 555-0115"),
        (david_id, "Acetaminophen", "500 mg", 2, "10 / 2028", "Austin", "David Kim", "david@medloop.org", "(512) 555-0188"),
        (jordan_id, "Loratadine", "10 mg", 2, "08 / 2028", "Seattle", "Jordan Lee", "buyer@medloop.org", "(206) 555-0173"),
        (priya_id, "Omeprazole", "20 mg", 1, "02 / 2029", "Denver", "Priya Nair", "priya@medloop.org", "(303) 555-0198"),
    ]

    with conn:
        for donor_id, med_name, strength, qty, exp, city, c_name, c_email, c_phone in practice_listings:
            if donor_id is None:
                continue
            dup = conn.execute(
                """
                SELECT id FROM medicines
                WHERE donor_id = ? AND lower(medicine_name) = lower(?) AND strength = ? AND city_area = ?
                LIMIT 1
                """,
                (donor_id, med_name, strength, city),
            ).fetchone()
            if dup is None:
                conn.execute(
                    """
                    INSERT INTO medicines
                    (donor_id, medicine_name, strength, quantity, expiry_date, city_area,
                     front_photo, back_photo, contact_name, contact_email, contact_phone,
                     status, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, NULL, NULL, ?, ?, ?, 'Approved', ?)
                    """,
                    (donor_id, med_name, strength, qty, exp, city, c_name, c_email, c_phone, now_str),
                )


# --- User & Auth Queries ---

def get_user_by_email(email: str) -> dict[str, Any] | None:
    conn = get_connection()
    row = conn.execute("SELECT * FROM users WHERE lower(email) = lower(?)", (email.strip(),)).fetchone()
    conn.close()
    return dict(row) if row else None


def create_password_reset_code(email: str, ttl_minutes: int = 15) -> tuple[dict[str, Any], str] | None:
    """Create a 6-digit password reset code (hashed in DB) for an existing account."""
    user = get_user_by_email(email)
    if user is None:
        return None

    code = f"{secrets.randbelow(1_000_000):06d}"
    now = datetime.now()
    expires = now + timedelta(minutes=ttl_minutes)

    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "UPDATE password_resets SET used = 1 WHERE user_id = ? AND used = 0",
                (user["id"],),
            )
            conn.execute(
                """
                INSERT INTO password_resets (user_id, code_hash, expires_at, used, created_at)
                VALUES (?, ?, ?, 0, ?)
                """,
                (
                    user["id"],
                    hash_password(code),
                    expires.isoformat(timespec="seconds"),
                    now.isoformat(timespec="seconds"),
                ),
            )
    finally:
        conn.close()
    return user, code


def reset_password_with_code(email: str, code: str, new_password: str) -> tuple[bool, str]:
    """Verify a 6-digit reset code and update the user's password."""
    clean_email = email.strip()
    clean_code = code.strip()
    if not clean_email or not clean_code:
        return False, "Enter your email and the 6-digit reset code."
    if len(new_password) < 6:
        return False, "New password must be at least 6 characters."

    user = get_user_by_email(clean_email)
    if user is None:
        return False, "Invalid or expired reset code."

    conn = get_connection()
    try:
        row = conn.execute(
            """
            SELECT * FROM password_resets
            WHERE user_id = ? AND used = 0
            ORDER BY id DESC LIMIT 1
            """,
            (user["id"],),
        ).fetchone()
        if row is None:
            return False, "Invalid or expired reset code."

        if datetime.now() > datetime.fromisoformat(row["expires_at"]):
            with conn:
                conn.execute("UPDATE password_resets SET used = 1 WHERE id = ?", (row["id"],))
            return False, "This reset code has expired. Request a new one."

        if not verify_password(clean_code, row["code_hash"]):
            return False, "Invalid or expired reset code."

        with conn:
            conn.execute(
                "UPDATE users SET password_hash = ? WHERE id = ?",
                (hash_password(new_password), user["id"]),
            )
            conn.execute("UPDATE password_resets SET used = 1 WHERE user_id = ?", (user["id"],))
        return True, "Password updated. You can now sign in with your new password."
    finally:
        conn.close()


def get_all_users_df() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query("SELECT id, name, email, role FROM users ORDER BY id ASC", conn)
    conn.close()
    return df


def _require_actor_role(conn: sqlite3.Connection, actor_id: int, allowed_roles: tuple[str, ...]) -> None:
    row = conn.execute("SELECT role FROM users WHERE id = ?", (actor_id,)).fetchone()
    if row is None or row["role"] not in allowed_roles:
        raise PermissionError("You do not have permission to perform this action.")


def create_user(name: str, email: str, password: str, role: str = "user", actor_id: int | None = None) -> int:
    if role not in ("user", "driver", "admin"):
        raise ValueError("Invalid role.")
    conn = get_connection()
    try:
        if role == "admin":
            if actor_id is None:
                raise PermissionError("Only master_admin can create admin accounts.")
            _require_actor_role(conn, actor_id, ("master_admin",))
        with conn:
            cur = conn.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
                (name.strip(), email.strip().lower(), hash_password(password), role),
            )
            return int(cur.lastrowid)
    except sqlite3.IntegrityError as exc:
        raise ValueError("An account with this email already exists.") from exc
    finally:
        conn.close()


def set_user_role(user_id: int, new_role: str, actor_id: int) -> None:
    if new_role not in ("user", "driver", "admin"):
        raise ValueError("Invalid role.")
    conn = get_connection()
    try:
        if new_role == "admin":
            _require_actor_role(conn, actor_id, ("master_admin",))
        else:
            _require_actor_role(conn, actor_id, ADMIN_ROLES)

        target = conn.execute("SELECT role FROM users WHERE id = ?", (user_id,)).fetchone()
        if target is None:
            raise ValueError("User not found.")
        if target["role"] == "master_admin":
            raise PermissionError("Cannot modify the master_admin account role.")
        if target["role"] == "admin":
            _require_actor_role(conn, actor_id, ("master_admin",))

        with conn:
            conn.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
    finally:
        conn.close()


# --- Admin Request Queries ---

def create_admin_request(
    user_id: int,
    applicant_name: str,
    applicant_type: str,
    contact_email: str,
    reason: str,
) -> int:
    if applicant_type not in ("Individual", "Organization"):
        raise ValueError("Applicant type must be Individual or Organization.")
    if not applicant_name.strip():
        raise ValueError("Full name or organization name is required.")
    if not contact_email.strip():
        raise ValueError("Contact email is required.")
    if not reason.strip():
        raise ValueError("Reason for applying is required.")

    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    try:
        user_row = conn.execute("SELECT role FROM users WHERE id = ?", (user_id,)).fetchone()
        if user_row is None:
            raise ValueError("Applicant account not found.")
        if user_row["role"] in ADMIN_ROLES:
            raise ValueError("This account already has admin access.")

        pending = conn.execute(
            "SELECT id FROM admin_requests WHERE user_id = ? AND status = 'Pending' LIMIT 1",
            (user_id,),
        ).fetchone()
        if pending is not None:
            raise ValueError("You already have a pending admin request.")

        with conn:
            cur = conn.execute(
                """
                INSERT INTO admin_requests
                (user_id, applicant_name, applicant_type, contact_email, reason, status, created_at)
                VALUES (?, ?, ?, ?, ?, 'Pending', ?)
                """,
                (
                    user_id,
                    applicant_name.strip(),
                    applicant_type,
                    contact_email.strip().lower(),
                    reason.strip(),
                    now_str,
                ),
            )
            return int(cur.lastrowid)
    finally:
        conn.close()


def get_latest_admin_request(user_id: int) -> dict[str, Any] | None:
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM admin_requests WHERE user_id = ? ORDER BY id DESC LIMIT 1",
        (user_id,),
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def get_admin_requests_df(status: str | None = None) -> pd.DataFrame:
    conn = get_connection()
    if status:
        df = pd.read_sql_query(
            """
            SELECT ar.*, u.name AS account_name, u.email AS account_email, u.role AS current_role
            FROM admin_requests ar
            JOIN users u ON ar.user_id = u.id
            WHERE ar.status = ?
            ORDER BY ar.id ASC
            """,
            conn,
            params=(status,),
        )
    else:
        df = pd.read_sql_query(
            """
            SELECT ar.*, u.name AS account_name, u.email AS account_email, u.role AS current_role
            FROM admin_requests ar
            JOIN users u ON ar.user_id = u.id
            ORDER BY ar.id DESC
            """,
            conn,
        )
    conn.close()
    return df


def review_admin_request(request_id: int, decision: str, actor_id: int) -> None:
    if decision not in ("Approved", "Denied"):
        raise ValueError("Decision must be Approved or Denied.")

    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    try:
        _require_actor_role(conn, actor_id, ("master_admin",))
        req = conn.execute("SELECT * FROM admin_requests WHERE id = ?", (request_id,)).fetchone()
        if req is None:
            raise ValueError("Admin request not found.")
        if req["status"] != "Pending":
            raise ValueError("This admin request has already been reviewed.")

        with conn:
            conn.execute(
                "UPDATE admin_requests SET status = ?, reviewed_by = ?, reviewed_at = ? WHERE id = ?",
                (decision, actor_id, now_str, request_id),
            )
            if decision == "Approved":
                target = conn.execute("SELECT role FROM users WHERE id = ?", (req["user_id"],)).fetchone()
                if target and target["role"] != "master_admin":
                    conn.execute("UPDATE users SET role = 'admin' WHERE id = ?", (req["user_id"],))
    finally:
        conn.close()


def appoint_admin_by_email(email: str, actor_id: int) -> dict[str, Any]:
    conn = get_connection()
    try:
        _require_actor_role(conn, actor_id, ("master_admin",))
        target = conn.execute(
            "SELECT id, name, email, role FROM users WHERE lower(email) = lower(?)",
            (email.strip(),),
        ).fetchone()
        if target is None:
            raise ValueError(f"No user found with email '{email.strip()}'.")
        if target["role"] == "master_admin":
            raise ValueError("This account is already master_admin.")
        if target["role"] == "admin":
            raise ValueError("This user is already an admin.")

        with conn:
            conn.execute("UPDATE users SET role = 'admin' WHERE id = ?", (target["id"],))
        return dict(target)
    finally:
        conn.close()


def get_default_driver_id() -> int | None:
    conn = get_connection()
    row = conn.execute("SELECT id FROM users WHERE role = 'driver' ORDER BY id ASC LIMIT 1").fetchone()
    conn.close()
    return int(row["id"]) if row else None


# --- Medicines Queries ---

def create_medicine(
    donor_id: int,
    medicine_name: str,
    strength: str,
    quantity: int,
    expiry_date: str,
    city_area: str,
    front_photo: str,
    back_photo: str,
    extra_photos: list[str] | None = None,
    contact_name: str | None = None,
    contact_email: str | None = None,
    contact_phone: str | None = None,
) -> int:
    now_str = datetime.now().isoformat(timespec="seconds")
    extra_json = json.dumps(extra_photos) if extra_photos else None
    conn = get_connection()
    with conn:
        cur = conn.execute(
            """
            INSERT INTO medicines
            (donor_id, medicine_name, strength, quantity, expiry_date, city_area,
             front_photo, back_photo, extra_photos, contact_name, contact_email, contact_phone,
             status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Pending review', ?)
            """,
            (
                donor_id,
                medicine_name.strip(),
                strength.strip(),
                int(quantity),
                expiry_date.strip(),
                city_area.strip(),
                front_photo,
                back_photo,
                extra_json,
                contact_name.strip() if contact_name and contact_name.strip() else None,
                contact_email.strip().lower() if contact_email and contact_email.strip() else None,
                contact_phone.strip() if contact_phone and contact_phone.strip() else None,
                now_str,
            ),
        )
        med_id = int(cur.lastrowid)
    conn.close()
    return med_id


def get_approved_medicines_df() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT m.id, m.donor_id, u.name AS donor_name, m.medicine_name, m.strength,
               m.quantity, m.expiry_date, m.city_area, m.front_photo, m.back_photo,
               m.extra_photos, m.status, m.created_at
        FROM medicines m
        JOIN users u ON m.donor_id = u.id
        WHERE m.status = 'Approved'
        ORDER BY m.id DESC
        """,
        conn,
    )
    conn.close()
    return df


def get_medicine_by_id(medicine_id: int) -> dict[str, Any] | None:
    conn = get_connection()
    row = conn.execute(
        """
        SELECT m.*, u.name AS donor_name, u.email AS donor_email
        FROM medicines m
        JOIN users u ON m.donor_id = u.id
        WHERE m.id = ?
        """,
        (int(medicine_id),),
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def get_approved_medicines_by_name(medicine_name: str) -> list[dict[str, Any]]:
    """Return all approved listings for a given medicine name across every donor."""
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT m.*, u.name AS donor_name, u.email AS donor_email
        FROM medicines m
        JOIN users u ON m.donor_id = u.id
        WHERE m.status = 'Approved' AND lower(trim(m.medicine_name)) = lower(trim(?))
        ORDER BY m.id DESC
        """,
        (medicine_name,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def create_seller_message(medicine_id: int, sender_id: int, recipient_id: int, message: str) -> int:
    text = message.strip()
    if not text:
        raise ValueError("Enter a message before sending.")
    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    try:
        with conn:
            cur = conn.execute(
                """
                INSERT INTO seller_messages (medicine_id, sender_id, recipient_id, message, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (int(medicine_id), int(sender_id), int(recipient_id), text, now_str),
            )
            return int(cur.lastrowid)
    finally:
        conn.close()


def get_seller_messages_for_listing(medicine_id: int, user_id: int) -> list[dict[str, Any]]:
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT sm.*, s.name AS sender_name
        FROM seller_messages sm
        JOIN users s ON sm.sender_id = s.id
        WHERE sm.medicine_id = ? AND (sm.sender_id = ? OR sm.recipient_id = ?)
        ORDER BY sm.id ASC
        """,
        (int(medicine_id), int(user_id), int(user_id)),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_pending_medicines_df() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT m.*, u.name AS donor_name
        FROM medicines m
        JOIN users u ON m.donor_id = u.id
        WHERE m.status = 'Pending review'
        ORDER BY m.id ASC
        """,
        conn,
    )
    conn.close()
    return df


def get_user_donations_df(user_id: int) -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT m.*,
               (SELECT r.reason FROM reviews r
                WHERE r.target_type = 'Medicine' AND r.target_id = m.id
                ORDER BY r.id DESC LIMIT 1) AS review_reason
        FROM medicines m
        WHERE m.donor_id = ?
        ORDER BY m.id DESC
        """,
        conn,
        params=(user_id,),
    )
    conn.close()
    return df


# --- Orders Queries ---

def create_order(medicine_id: int, buyer_id: int) -> int:
    now_str = datetime.now().isoformat(timespec="seconds")
    driver_id = get_default_driver_id()
    conn = get_connection()
    with conn:
        med = conn.execute("SELECT status, donor_id FROM medicines WHERE id = ?", (medicine_id,)).fetchone()
        if not med:
            raise ValueError("Medicine listing not found.")
        if med["status"] != "Approved":
            raise ValueError("This medicine is no longer available.")
        cur = conn.execute(
            """
            INSERT INTO orders (medicine_id, buyer_id, driver_id, status, created_at)
            VALUES (?, ?, ?, 'Purchased', ?)
            """,
            (medicine_id, buyer_id, driver_id, now_str),
        )
        conn.execute("UPDATE medicines SET status = 'Purchased' WHERE id = ?", (medicine_id,))
        order_id = int(cur.lastrowid)
    conn.close()
    return order_id


def submit_pickup_photos(order_id: int, driver_id: int, front_photo: str, back_photo: str) -> None:
    conn = get_connection()
    with conn:
        conn.execute(
            """
            UPDATE orders
            SET driver_id = ?, pickup_front_photo = ?, pickup_back_photo = ?, status = 'Pickup photos sent'
            WHERE id = ?
            """,
            (driver_id, front_photo, back_photo, order_id),
        )
    conn.close()


def mark_order_delivered(order_id: int) -> None:
    conn = get_connection()
    with conn:
        row = conn.execute("SELECT medicine_id, status FROM orders WHERE id = ?", (order_id,)).fetchone()
        if not row:
            raise ValueError("Order not found.")
        if row["status"] != "Admin approved":
            raise ValueError("Delivery can only be completed after admin approval.")
        conn.execute("UPDATE orders SET status = 'Delivered' WHERE id = ?", (order_id,))
        conn.execute("UPDATE medicines SET status = 'Delivered' WHERE id = ?", (row["medicine_id"],))
    conn.close()


def get_pending_order_reviews_df() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT o.*, m.medicine_name, m.strength, m.quantity, m.expiry_date, m.city_area,
               m.front_photo AS listing_front_photo, m.back_photo AS listing_back_photo,
               b.name AS buyer_name, d.name AS driver_name
        FROM orders o
        JOIN medicines m ON o.medicine_id = m.id
        JOIN users b ON o.buyer_id = b.id
        LEFT JOIN users d ON o.driver_id = d.id
        WHERE o.status = 'Pickup photos sent'
        ORDER BY o.id ASC
        """,
        conn,
    )
    conn.close()
    return df


def get_driver_orders_df(driver_id: int | None = None) -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT o.*, m.medicine_name, m.strength, m.quantity, m.expiry_date, m.city_area,
               b.name AS buyer_name, donor.name AS donor_name,
               (SELECT r.reason FROM reviews r
                WHERE r.target_type = 'Order' AND r.target_id = o.id
                ORDER BY r.id DESC LIMIT 1) AS review_reason
        FROM orders o
        JOIN medicines m ON o.medicine_id = m.id
        JOIN users b ON o.buyer_id = b.id
        JOIN users donor ON m.donor_id = donor.id
        ORDER BY o.id DESC
        """,
        conn,
    )
    conn.close()
    return df


def get_user_orders_df(user_id: int) -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT o.*, m.medicine_name, m.strength, m.quantity, m.expiry_date, m.city_area,
               (SELECT r.reason FROM reviews r
                WHERE r.target_type = 'Order' AND r.target_id = o.id
                ORDER BY r.id DESC LIMIT 1) AS review_reason
        FROM orders o
        JOIN medicines m ON o.medicine_id = m.id
        WHERE o.buyer_id = ?
        ORDER BY o.id DESC
        """,
        conn,
        params=(user_id,),
    )
    conn.close()
    return df


# --- Admin Review Decisions ---

def record_review(
    target_type: str,
    target_id: int,
    reviewer_id: int,
    decision: str,
    reason: str = "",
) -> None:
    if decision == "Rejected" and not reason.strip():
        raise ValueError("A reason is required when rejecting.")

    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    try:
        _require_actor_role(conn, reviewer_id, ADMIN_ROLES)
        with conn:
            conn.execute(
                """
                INSERT INTO reviews (target_type, target_id, reviewer_id, decision, reason, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (target_type, target_id, reviewer_id, decision, reason.strip(), now_str),
            )
            if target_type == "Medicine":
                new_status = "Approved" if decision == "Approved" else "Rejected"
                conn.execute("UPDATE medicines SET status = ? WHERE id = ?", (new_status, target_id))
            elif target_type == "Order":
                new_status = "Admin approved" if decision == "Approved" else "Held"
                conn.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, target_id))
    finally:
        conn.close()


# --- Dashboard Summary ---

def get_dashboard_metrics() -> dict[str, int]:
    conn = get_connection()
    approved_listings = conn.execute("SELECT COUNT(*) FROM medicines WHERE status = 'Approved'").fetchone()[0]
    approved_units = conn.execute("SELECT COALESCE(SUM(quantity), 0) FROM medicines WHERE status = 'Approved'").fetchone()[0]
    deliveries_completed = conn.execute("SELECT COUNT(*) FROM orders WHERE status = 'Delivered'").fetchone()[0]
    pending_reviews = (
        conn.execute("SELECT COUNT(*) FROM medicines WHERE status = 'Pending review'").fetchone()[0]
        + conn.execute("SELECT COUNT(*) FROM orders WHERE status = 'Pickup photos sent'").fetchone()[0]
    )
    conn.close()
    return {
        "approved_listings": int(approved_listings),
        "approved_units": int(approved_units),
        "deliveries_completed": int(deliveries_completed),
        "pending_reviews": int(pending_reviews),
    }
