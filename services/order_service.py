"""Indexed customer history and shipment alerts."""
import re
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
HISTORY = """
SELECT o.*, c.customer_name FROM orders o JOIN customers c USING(customer_phone)
WHERE o.customer_phone=? ORDER BY o.created_at DESC, o.order_id DESC
"""


def normalize(value):
    if isinstance(value, str):
        identifier = value.strip()
        if re.fullmatch("[a-zA-Z0-9]{1,40}", identifier):
            return identifier.upper()
    return None


def customer_orders(db, phone):
    return [dict(row) for row in db.execute(HISTORY, (normalize(phone),))]


def latest_order(db, phone):
    row = db.execute(HISTORY + " LIMIT 1", (normalize(phone),)).fetchone()
    return dict(row) if row else None


def search_orders(db, value):
    """Resolve a phone, order ID or tracking identifier before loading history."""
    key = normalize(value)
    if not key:
        return []
    if key.isdigit():
        row = db.execute("SELECT customer_phone FROM customers WHERE customer_phone=?",
                         (key,)).fetchone()
    else:
        row = db.execute("SELECT customer_phone FROM orders WHERE order_id=? OR awb=?",
                         (key, key)).fetchone()
    return customer_orders(db, row[0]) if row else []


def delayed(order, reference=None):
    """Return None for a shipment of unknown age. Naive dates are IST."""
    if order["status"] != "shipped":
        return False
    if not order["shipped_at"]:
        return None
    now = reference or datetime.now(IST)
    if now.tzinfo:
        now = now.astimezone(IST).replace(tzinfo=None)
    return now - datetime.fromisoformat(order["shipped_at"]) > timedelta(days=7)
