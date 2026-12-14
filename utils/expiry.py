"""Expiry-date tracking and status band calculations."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class ExpiryInfo:
    days_left: int
    band: str        # "Green", "Amber", "Red", "Expired"
    label: str       # Human-readable badge text
    color: str       # Hex color for UI / charts
    bg_color: str    # Soft background tint for pills
    is_expired: bool


def parse_date(value: str | date | datetime) -> date:
    """Convert an ISO date string, datetime, or date into a date object."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def days_until_expiry(expiry_date: str | date | datetime, today: date | None = None) -> int:
    """Calculate days remaining until expiry (negative if in the past)."""
    ref = today or date.today()
    exp = parse_date(expiry_date)
    return (exp - ref).days


def get_expiry_info(expiry_date: str | date | datetime, today: date | None = None) -> ExpiryInfo:
    """Classify a medicine's expiry date into Green, Amber, Red, or Expired bands."""
    days = days_until_expiry(expiry_date, today=today)
    if days <= 0:
        return ExpiryInfo(
            days_left=days,
            band="Expired",
            label="Expired",
            color="#991B1B",
            bg_color="#FEE2E2",
            is_expired=True,
        )
    if days < 90:
        return ExpiryInfo(
            days_left=days,
            band="Red",
            label=f"Under 3 months ({days}d left)",
            color="#DC2626",
            bg_color="#FEE2E2",
            is_expired=False,
        )
    if days <= 180:
        return ExpiryInfo(
            days_left=days,
            band="Amber",
            label=f"3–6 months ({days}d left)",
            color="#B45309",
            bg_color="#FEF3C7",
            is_expired=False,
        )
    return ExpiryInfo(
        days_left=days,
        band="Green",
        label=f"Over 6 months ({days}d left)",
        color="#14532D",
        bg_color="#DCFCE7",
        is_expired=False,
    )
