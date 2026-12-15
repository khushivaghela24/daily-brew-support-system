"""SQLite storage for the synthetic Daily Brew demo."""
import csv
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
DB = DATA / "support.sqlite3"
DEMO_ID = 0x44425257
SCHEMA = """
CREATE TABLE customers (
    customer_phone TEXT PRIMARY KEY NOT NULL CHECK(length(customer_phone)=10),
    customer_name TEXT NOT NULL CHECK(trim(customer_name)<>'')
);
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY NOT NULL CHECK(order_id<>''),
    customer_phone TEXT NOT NULL REFERENCES customers,
    created_at TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('packed','shipped','delivered','returned')),
    courier TEXT,
    awb TEXT UNIQUE,
    pincode TEXT NOT NULL CHECK(length(pincode)=6),
    items TEXT NOT NULL CHECK(items<>''),
    total INTEGER NOT NULL CHECK(typeof(total)='integer' AND total>0),
    shipped_at TEXT CHECK(shipped_at IS NULL OR
                          (shipped_at>=created_at AND status<>'packed')),
    CHECK(status<>'packed' OR (awb IS NULL AND courier IS NULL))
);
CREATE TABLE tickets (
    ticket_id TEXT PRIMARY KEY NOT NULL CHECK(ticket_id<>''),
    customer_phone TEXT NOT NULL REFERENCES customers,
    created_at TEXT NOT NULL,
    channel TEXT NOT NULL CHECK(channel<>''),
    message TEXT NOT NULL CHECK(message<>''),
    status TEXT NOT NULL CHECK(status IN ('open','closed'))
);
CREATE INDEX history ON orders(customer_phone, created_at DESC, order_id DESC);
CREATE INDEX ticket_status ON tickets(status, customer_phone, ticket_id);
"""


def connect(path=DB, *, create=False):
    """Open existing data read-only unless explicitly initializing."""
    mode = "rwc" if create else "ro"
    db = sqlite3.connect(f"{path.resolve().as_uri()}?mode={mode}", uri=True)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db


def records(directory, filename, header):
    with (directory / filename).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        fields = header.split()
        if next(reader, None) != fields:
            raise ValueError(f"Unexpected header in {filename}")
        for row in reader:
            if len(row) != len(fields):
                raise ValueError(f"Invalid row {reader.line_num} in {filename}")
            yield row


def timestamp(value):
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo or parsed.isoformat(timespec="seconds") != value:
        raise ValueError("Expected local YYYY-MM-DDTHH:MM:SS")


def import_data(db, directory):
    dates = {}
    for oid, value in records(directory, "shipment_dates.csv", "order_id shipped_at"):
        timestamp(value)
        if oid in dates:
            raise ValueError("Duplicate shipment")
        dates[oid] = value

    names = {}
    header = "order_id customer_phone customer_name created_at status courier awb pincode items total"
    for row in records(directory, "orders.csv", header):
        oid, phone, name, created, status, courier, awb, pin, items, total = row
        timestamp(created)
        if not phone.isdigit() or not pin.isdigit():
            raise ValueError("Invalid phone or PIN")
        if phone not in names:
            db.execute("INSERT INTO customers VALUES (?,?)", (phone, name))
            names[phone] = name
        elif names[phone] != name:
            raise ValueError("Conflicting names for customer")
        db.execute("INSERT INTO orders VALUES (?,?,?,?,?,?,?,?,?,?)",
                   (oid, phone, created, status, courier or None, awb or None,
                    pin, items, total, dates.pop(oid, None)))
    if dates or db.execute("SELECT count(*) FROM orders").fetchone()[0] != 1000:
        raise ValueError("Expected 1000 orders and no unmatched shipments")

    header = "ticket_id customer_phone created_at channel message status"
    for row in records(directory, "tickets.csv", header):
        timestamp(row[2])
        db.execute("INSERT INTO tickets VALUES (?,?,?,?,?,?)", row)
    if not db.execute("SELECT 1 FROM tickets LIMIT 1").fetchone():
        raise ValueError("Empty tickets dataset")


def initialize(directory=DATA):
    """Atomically refresh only a recognized demo or initialize an empty file."""
    path = directory / DB.name
    with closing(connect(path, create=True)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        marker = db.execute("PRAGMA application_id").fetchone()[0]
        if marker == DEMO_ID:
            db.execute("DELETE FROM tickets")
            db.execute("DELETE FROM orders")
            db.execute("DELETE FROM customers")
        elif marker or db.execute("SELECT 1 FROM sqlite_master").fetchone():
            raise ValueError("Refusing to replace a non-demo database")
        else:
            for statement in SCHEMA.strip().rstrip(";").split(";"):
                db.execute(statement)
            db.execute(f"PRAGMA application_id={DEMO_ID}")
        import_data(db, directory)
    return path
