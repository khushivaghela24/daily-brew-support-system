"""Load tickets, latest orders and alerts in one query."""
from services.order_service import delayed, normalize

COUNT = "SELECT count(*) FROM tickets WHERE status='open' AND customer_phone=?"
DETAILS = """
SELECT t.*, c.customer_name, o.order_id, o.created_at AS ordered_at,
       o.status AS order_status, o.courier, o.awb, o.shipped_at,
       o.items, o.total, o.pincode,
       (SELECT count(*) FROM tickets x
        WHERE x.status='open' AND x.customer_phone=t.customer_phone) AS open_count
FROM tickets t JOIN customers c USING(customer_phone)
LEFT JOIN orders o ON o.order_id=(
    SELECT order_id FROM orders WHERE customer_phone=t.customer_phone
    ORDER BY created_at DESC, order_id DESC LIMIT 1
)
"""


def open_count(db, phone):
    return db.execute(COUNT, (normalize(phone),)).fetchone()[0]


def details(row, reference):
    customer = {k: row[k] for k in ("customer_phone", "customer_name")}
    ticket = {k: row[k] for k in ("ticket_id", "created_at", "channel",
                                  "message", "status", "customer_phone")}
    order = None
    if row["order_id"]:
        order = {k: row[k] for k in ("order_id", "courier", "awb", "shipped_at",
                                     "items", "total", "pincode")}
        order.update(customer, created_at=row["ordered_at"], status=row["order_status"])
    return dict(ticket=ticket, customer=customer, latest_order=order,
                open_count=row["open_count"], multiple=row["open_count"] > 1,
                delayed=delayed(order, reference) if order else None)


def open_tickets(db, reference=None):
    query = DETAILS + " WHERE t.status='open' ORDER BY t.customer_phone, t.ticket_id"
    return [details(row, reference) for row in db.execute(query)]


def get_ticket(db, ticket_id, reference=None):
    row = db.execute(DETAILS + " WHERE t.ticket_id=?", (normalize(ticket_id),)).fetchone()
    return details(row, reference) if row else None
