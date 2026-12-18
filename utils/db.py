"""SQLite database layer for Medicine Waste Reduction & Donation Platform (v2)."""

from __future__ import annotations

import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

import bcrypt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "medloop_v2.db"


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


def init_db() -> None:
    """Initialize v2 schema (users, medicines, orders, reviews) and seed starter data."""
    conn = get_connection()
    with conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK (role IN ('user', 'driver', 'admin'))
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
            """
        )

    _seed_if_empty(conn)
    conn.close()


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


# --- User & Auth Queries ---

def get_user_by_email(email: str) -> dict[str, Any] | None:
    conn = get_connection()
    row = conn.execute("SELECT * FROM users WHERE lower(email) = lower(?)", (email.strip(),)).fetchone()
    conn.close()
    return dict(row) if row else None


def get_all_users_df() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query("SELECT id, name, email, role FROM users ORDER BY id ASC", conn)
    conn.close()
    return df


def create_user(name: str, email: str, password: str, role: str = "user") -> int:
    if role not in ("user", "driver", "admin"):
        raise ValueError("Invalid role.")
    conn = get_connection()
    try:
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


def set_user_role(user_id: int, new_role: str) -> None:
    if new_role not in ("user", "driver", "admin"):
        raise ValueError("Invalid role.")
    conn = get_connection()
    with conn:
        conn.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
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
) -> int:
    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    with conn:
        cur = conn.execute(
            """
            INSERT INTO medicines
            (donor_id, medicine_name, strength, quantity, expiry_date, city_area,
             front_photo, back_photo, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Pending review', ?)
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
               m.status, m.created_at
        FROM medicines m
        JOIN users u ON m.donor_id = u.id
        WHERE m.status = 'Approved'
        ORDER BY m.id DESC
        """,
        conn,
    )
    conn.close()
    return df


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
