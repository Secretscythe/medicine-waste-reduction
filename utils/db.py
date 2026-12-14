"""SQLite database layer for Medicine Waste Reduction & Donation Platform."""

from __future__ import annotations

import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

import pandas as pd

from utils.expiry import get_expiry_info

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "medicine_donations.db"

MEDICINE_CATEGORIES = [
    "Pain Relief",
    "Vitamins & Supplements",
    "Allergy & Respiratory",
    "Digestive Health",
    "First Aid & Topical",
    "Cardiovascular",
    "Diabetes Care",
    "Antibiotics (Sealed Rx)",
    "Other",
]

PACKAGING_CONDITIONS = [
    "Sealed & unopened (original box)",
    "Unopened blister pack (factory sealed)",
    "Factory-sealed bottle (intact safety ring)",
]


def get_connection() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    """Create tables if needed, seed starter data on first run, and sync expired items."""
    conn = get_connection()
    with conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS donations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                donor_name TEXT NOT NULL,
                donor_contact TEXT NOT NULL,
                medicine_name TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'Other',
                strength TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                expiry_date TEXT NOT NULL,
                packaging_condition TEXT NOT NULL,
                city TEXT NOT NULL,
                photo_path TEXT,
                status TEXT NOT NULL DEFAULT 'Listed',
                review_status TEXT NOT NULL DEFAULT 'Approved',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS organizations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                city TEXT NOT NULL,
                lat REAL,
                lon REAL,
                contact TEXT NOT NULL,
                accepted_categories TEXT NOT NULL,
                opening_hours TEXT NOT NULL DEFAULT 'Mon–Fri 9:00 AM – 5:00 PM',
                verified INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                donation_id INTEGER NOT NULL,
                organization_id INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                notes TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY (donation_id) REFERENCES donations(id) ON DELETE CASCADE,
                FOREIGN KEY (organization_id) REFERENCES organizations(id) ON DELETE CASCADE
            );
            """
        )

    _seed_if_empty(conn)
    conn.close()
    sync_expired_donations()


def _seed_if_empty(conn: sqlite3.Connection) -> None:
    org_count = conn.execute("SELECT COUNT(*) FROM organizations").fetchone()[0]
    if org_count > 0:
        return

    now_str = datetime.now().isoformat(timespec="seconds")
    today = date.today()

    seed_orgs = [
        (
            "GreenBridge Community Clinic",
            "214 Elmwood Ave",
            "Austin",
            30.2672,
            -97.7431,
            "donations@greenbridgeclinic.org | (512) 555-0142",
            "Pain Relief, Vitamins & Supplements, Allergy & Respiratory, First Aid & Topical",
            "Mon–Sat 8:30 AM – 6:00 PM",
            1,
            now_str,
        ),
        (
            "CareShare Medical Relief",
            "890 Harbor Blvd, Suite 12",
            "Seattle",
            47.6062,
            -122.3321,
            "intake@caresharerelief.org | (206) 555-0198",
            "Pain Relief, Cardiovascular, Diabetes Care, Digestive Health, Vitamins & Supplements",
            "Mon–Fri 9:00 AM – 5:30 PM",
            1,
            now_str,
        ),
        (
            "Mercy Neighborhood Pharmacy & Aid",
            "455 Oakridge St",
            "Denver",
            39.7392,
            -104.9903,
            "rx-aid@mercyneighborhood.org | (303) 555-0115",
            "Pain Relief, Allergy & Respiratory, Digestive Health, First Aid & Topical, Antibiotics (Sealed Rx)",
            "Tue–Sat 9:00 AM – 5:00 PM",
            1,
            now_str,
        ),
        (
            "HopeHands Health Foundation",
            "1203 Peachtree Way",
            "Atlanta",
            33.7490,
            -84.3880,
            "support@hopehandshealth.org | (404) 555-0174",
            "Vitamins & Supplements, First Aid & Topical, Pain Relief, Diabetes Care",
            "Mon–Fri 8:00 AM – 4:30 PM",
            1,
            now_str,
        ),
        (
            "Harborview Free Health Center",
            "78 Beacon St",
            "Boston",
            42.3601,
            -71.0589,
            "supplies@harborviewfree.org | (617) 555-0163",
            "Allergy & Respiratory, Cardiovascular, Pain Relief, Digestive Health",
            "Mon–Fri 9:00 AM – 6:00 PM",
            1,
            now_str,
        ),
        (
            "Sunrise Mobile Outreach Clinic",
            "310 Mesa Verde Rd",
            "Austin",
            30.2950,
            -97.7210,
            "hello@sunrisemobile.org | (512) 555-0189",
            "Pain Relief, First Aid & Topical, Vitamins & Supplements",
            "Wed–Sun 10:00 AM – 4:00 PM",
            0,  # Pending admin verification
            now_str,
        ),
    ]

    with conn:
        conn.executemany(
            """
            INSERT INTO organizations
            (name, address, city, lat, lon, contact, accepted_categories, opening_hours, verified, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            seed_orgs,
        )

    seed_donations = [
        ("Maya Patel", "maya.p@example.com", "Ibuprofen", "Pain Relief", "200 mg", 3, (today + timedelta(days=290)).isoformat(), PACKAGING_CONDITIONS[0], "Austin", None, "Listed", "Approved", now_str),
        ("Daniel Kim", "d.kim@example.com", "Cetirizine (Allergy Relief)", "Allergy & Respiratory", "10 mg", 2, (today + timedelta(days=145)).isoformat(), PACKAGING_CONDITIONS[1], "Seattle", None, "Listed", "Approved", now_str),
        ("Elena Morales", "elena.m@example.com", "Vitamin D3", "Vitamins & Supplements", "2000 IU", 4, (today + timedelta(days=410)).isoformat(), PACKAGING_CONDITIONS[2], "Austin", None, "Listed", "Approved", now_str),
        ("Marcus Johnson", "m.johnson@example.com", "Omeprazole", "Digestive Health", "20 mg", 2, (today + timedelta(days=62)).isoformat(), PACKAGING_CONDITIONS[0], "Denver", None, "Listed", "Approved", now_str),
        ("Priya Nair", "priya.n@example.com", "Acetaminophen", "Pain Relief", "500 mg", 5, (today + timedelta(days=240)).isoformat(), PACKAGING_CONDITIONS[2], "Boston", None, "Requested", "Approved", now_str),
        ("Liam O'Connor", "liam.oc@example.com", "Hydrocortisone Cream 1%", "First Aid & Topical", "1% (30 g)", 3, (today + timedelta(days=120)).isoformat(), PACKAGING_CONDITIONS[0], "Atlanta", None, "Listed", "Approved", now_str),
        ("Sofia Chen", "sofia.c@example.com", "Oral Rehydration Salts", "Digestive Health", "10 sachets", 6, (today + timedelta(days=340)).isoformat(), PACKAGING_CONDITIONS[0], "Seattle", None, "Accepted", "Approved", now_str),
        ("Noah Brooks", "noah.b@example.com", "Loratadine", "Allergy & Respiratory", "10 mg", 2, (today + timedelta(days=48)).isoformat(), PACKAGING_CONDITIONS[1], "Boston", None, "Listed", "Pending", now_str),
        ("Amina Hassan", "amina.h@example.com", "Multivitamin Tablets", "Vitamins & Supplements", "60 count", 2, (today + timedelta(days=215)).isoformat(), PACKAGING_CONDITIONS[2], "Denver", None, "Completed", "Approved", now_str),
        ("Lucas Rivera", "lucas.r@example.com", "Antiseptic First Aid Spray", "First Aid & Topical", "100 ml", 4, (today + timedelta(days=165)).isoformat(), PACKAGING_CONDITIONS[2], "Austin", None, "Completed", "Approved", now_str),
    ]

    with conn:
        conn.executemany(
            """
            INSERT INTO donations
            (donor_name, donor_contact, medicine_name, category, strength, quantity, expiry_date,
             packaging_condition, city, photo_path, status, review_status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            seed_donations,
        )

    seed_requests = [
        (5, 5, "Pending", "We can pick up on Thursday afternoon for our community clinic.", now_str, now_str),
        (7, 2, "Accepted", "Confirmed drop-off at Harbor Blvd reception desk.", now_str, now_str),
        (9, 3, "Completed", "Received sealed and verified by our pharmacist. Thank you!", now_str, now_str),
        (10, 1, "Completed", "Delivered to Elmwood clinic and logged into inventory.", now_str, now_str),
    ]

    with conn:
        conn.executemany(
            """
            INSERT INTO requests (donation_id, organization_id, status, notes, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            seed_requests,
        )


def sync_expired_donations() -> int:
    """Mark any active donation with a past expiry date as Expired."""
    today_iso = date.today().isoformat()
    conn = get_connection()
    with conn:
        cur = conn.execute(
            """
            UPDATE donations
            SET status = 'Expired'
            WHERE expiry_date <= ?
              AND status IN ('Listed', 'Requested', 'Accepted')
            """,
            (today_iso,),
        )
        updated = cur.rowcount
        # Also cancel any pending requests linked to newly expired donations
        conn.execute(
            """
            UPDATE requests
            SET status = 'Cancelled', updated_at = ?
            WHERE status = 'Pending'
              AND donation_id IN (SELECT id FROM donations WHERE status = 'Expired')
            """,
            (datetime.now().isoformat(timespec="seconds"),),
        )
    conn.close()
    return updated


def create_donation(
    donor_name: str,
    donor_contact: str,
    medicine_name: str,
    category: str,
    strength: str,
    quantity: int,
    expiry_date: date,
    packaging_condition: str,
    city: str,
    photo_path: str | None = None,
) -> int:
    """Insert a new medicine donation after validating expiry."""
    if expiry_date <= date.today():
        raise ValueError("Expired medicines cannot be registered for donation.")

    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    with conn:
        cur = conn.execute(
            """
            INSERT INTO donations
            (donor_name, donor_contact, medicine_name, category, strength, quantity,
             expiry_date, packaging_condition, city, photo_path, status, review_status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Listed', 'Pending', ?)
            """,
            (
                donor_name.strip(),
                donor_contact.strip(),
                medicine_name.strip(),
                category,
                strength.strip(),
                int(quantity),
                expiry_date.isoformat(),
                packaging_condition,
                city.strip(),
                photo_path,
                now_str,
            ),
        )
        donation_id = int(cur.lastrowid)
    conn.close()
    return donation_id


def get_donations_df(include_private: bool = False, include_expired: bool = False) -> pd.DataFrame:
    """Return donations enriched with expiry metrics. Private contact is omitted by default."""
    sync_expired_donations()
    conn = get_connection()
    cols = (
        "id, donor_name, donor_contact, medicine_name, category, strength, quantity, "
        "expiry_date, packaging_condition, city, photo_path, status, review_status, created_at"
        if include_private
        else "id, donor_name, medicine_name, category, strength, quantity, "
        "expiry_date, packaging_condition, city, photo_path, status, review_status, created_at"
    )
    query = f"SELECT {cols} FROM donations"
    if not include_expired:
        query += " WHERE status != 'Expired' AND review_status != 'Rejected'"
    query += " ORDER BY id DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()

    if df.empty:
        df["days_left"] = pd.Series(dtype="int64")
        df["expiry_band"] = pd.Series(dtype="object")
        df["expiry_label"] = pd.Series(dtype="object")
        return df

    infos = df["expiry_date"].apply(get_expiry_info)
    df["days_left"] = infos.apply(lambda i: i.days_left)
    df["expiry_band"] = infos.apply(lambda i: i.band)
    df["expiry_label"] = infos.apply(lambda i: i.label)
    return df


def get_organizations_df(verified_only: bool = True) -> pd.DataFrame:
    conn = get_connection()
    query = "SELECT * FROM organizations"
    if verified_only:
        query += " WHERE verified = 1"
    query += " ORDER BY name ASC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def create_organization(
    name: str,
    address: str,
    city: str,
    contact: str,
    accepted_categories: list[str],
    opening_hours: str,
    lat: float | None = None,
    lon: float | None = None,
) -> int:
    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    with conn:
        cur = conn.execute(
            """
            INSERT INTO organizations
            (name, address, city, lat, lon, contact, accepted_categories, opening_hours, verified, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, ?)
            """,
            (
                name.strip(),
                address.strip(),
                city.strip(),
                lat,
                lon,
                contact.strip(),
                ", ".join(accepted_categories),
                opening_hours.strip(),
                now_str,
            ),
        )
        org_id = int(cur.lastrowid)
    conn.close()
    return org_id


def set_organization_verified(org_id: int, verified: bool) -> None:
    conn = get_connection()
    with conn:
        conn.execute("UPDATE organizations SET verified = ? WHERE id = ?", (1 if verified else 0, org_id))
    conn.close()


def set_donation_review_status(donation_id: int, review_status: str) -> None:
    conn = get_connection()
    with conn:
        conn.execute(
            "UPDATE donations SET review_status = ? WHERE id = ?",
            (review_status, donation_id),
        )
    conn.close()


def create_request(donation_id: int, organization_id: int, notes: str = "") -> int:
    """Create a donation request from a verified NGO and mark the donation Requested."""
    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    with conn:
        row = conn.execute(
            "SELECT status, expiry_date FROM donations WHERE id = ?",
            (donation_id,),
        ).fetchone()
        if not row:
            raise ValueError("Donation not found.")
        if row["status"] != "Listed":
            raise ValueError(f"This medicine is currently '{row['status']}' and cannot be requested.")
        if row["expiry_date"] <= date.today().isoformat():
            raise ValueError("This medicine has expired.")

        cur = conn.execute(
            """
            INSERT INTO requests (donation_id, organization_id, status, notes, created_at, updated_at)
            VALUES (?, ?, 'Pending', ?, ?, ?)
            """,
            (donation_id, organization_id, notes.strip(), now_str, now_str),
        )
        conn.execute(
            "UPDATE donations SET status = 'Requested' WHERE id = ?",
            (donation_id,),
        )
        req_id = int(cur.lastrowid)
    conn.close()
    return req_id


def update_request_status(request_id: int, new_status: str) -> None:
    """Transition a request through Pending -> Accepted -> Completed (or Declined/Cancelled)."""
    now_str = datetime.now().isoformat(timespec="seconds")
    conn = get_connection()
    with conn:
        req = conn.execute(
            "SELECT donation_id FROM requests WHERE id = ?",
            (request_id,),
        ).fetchone()
        if not req:
            raise ValueError("Request not found.")
        donation_id = req["donation_id"]

        conn.execute(
            "UPDATE requests SET status = ?, updated_at = ? WHERE id = ?",
            (new_status, now_str, request_id),
        )

        if new_status == "Accepted":
            conn.execute("UPDATE donations SET status = 'Accepted' WHERE id = ?", (donation_id,))
        elif new_status == "Completed":
            conn.execute("UPDATE donations SET status = 'Completed' WHERE id = ?", (donation_id,))
        elif new_status in ("Declined", "Cancelled"):
            # Return the medicine to Listed if it has not expired
            don = conn.execute("SELECT expiry_date FROM donations WHERE id = ?", (donation_id,)).fetchone()
            next_don_status = "Listed" if (don and don["expiry_date"] > date.today().isoformat()) else "Expired"
            conn.execute("UPDATE donations SET status = ? WHERE id = ?", (next_don_status, donation_id))
    conn.close()


def get_requests_df() -> pd.DataFrame:
    """Return joined requests, donations (no private donor contact), and organization info."""
    sync_expired_donations()
    conn = get_connection()
    df = pd.read_sql_query(
        """
        SELECT
            r.id AS request_id,
            r.donation_id,
            r.organization_id,
            r.status AS request_status,
            r.notes,
            r.created_at,
            r.updated_at,
            d.medicine_name,
            d.strength,
            d.quantity,
            d.category,
            d.expiry_date,
            d.city AS donation_city,
            d.donor_name,
            d.status AS donation_status,
            o.name AS organization_name,
            o.city AS organization_city,
            o.contact AS organization_contact
        FROM requests r
        JOIN donations d ON r.donation_id = d.id
        JOIN organizations o ON r.organization_id = o.id
        ORDER BY r.id DESC
        """,
        conn,
    )
    conn.close()
    if not df.empty:
        infos = df["expiry_date"].apply(get_expiry_info)
        df["days_left"] = infos.apply(lambda i: i.days_left)
        df["expiry_band"] = infos.apply(lambda i: i.band)
    return df


def get_summary_metrics() -> dict[str, Any]:
    """Quick platform-wide metrics for the Home page and Dashboard."""
    df = get_donations_df(include_private=False, include_expired=False)
    orgs = get_organizations_df(verified_only=True)
    available = df[df["status"] == "Listed"] if not df.empty else df
    completed = df[df["status"] == "Completed"] if not df.empty else df
    expiring_soon = available[available["expiry_band"] == "Red"] if not available.empty else available

    return {
        "available_listings": int(len(available)),
        "available_units": int(available["quantity"].sum()) if not available.empty else 0,
        "completed_donations": int(len(completed)),
        "completed_units": int(completed["quantity"].sum()) if not completed.empty else 0,
        "verified_ngos": int(len(orgs)),
        "expiring_soon": int(len(expiring_soon)),
    }
