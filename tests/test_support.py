"""Offline checks using only temporary synthetic data."""
import csv
import sqlite3
import unittest
from contextlib import closing
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.generate_order_data import REFERENCE, generate
from services.database import DB, connect, initialize
from services.order_service import customer_orders, delayed, latest_order, search_orders
from services.reply_service import suggested_reply
from services.ticket_service import get_ticket, open_count, open_tickets
from support_tool import edit_draft, run


class Demo(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory()))
        generate(self.root)

    def rows(self, name):
        with (self.root / name).open(newline="", encoding="utf-8") as source:
            return list(csv.DictReader(source))

    def database(self):
        return self.enterContext(closing(connect(initialize(self.root), create=True)))

    def test_samples(self):
        expected = [
            "DB10231|9876500011|Asha R|2026-11-20T10:12:00|shipped|Delhivery|DL883201|560034|Cold Brew 6-pack x1|540",
            "DB10232|9876500022|Rohit K|2026-11-21T14:40:00|delivered|BlueDart|BD772110|400050|Beans 250g x2|798",
            "DB10233|9876500011|Asha R|2026-11-25T09:05:00|packed|||560034|Instant Coffee x3|747",
            "DB10234|9876500033|Meera S|2026-11-18T18:22:00|returned|Delhivery|DL883355|110017|Cold Brew 6-pack x1|540",
        ]
        tickets = [
            "T501|9876500011|2026-11-26T11:00:00|whatsapp|where is my order??|open",
            "T502|9876500033|2026-11-26T12:30:00|email|I never got my coffee, refund please|open",
        ]
        for name, samples in [("orders.csv", expected), ("tickets.csv", tickets)]:
            rows = self.rows(name)[:len(samples)]
            self.assertEqual(["|".join(r.values()) for r in rows], samples)

    def test_generation(self):
        rows = self.rows("orders.csv")
        self.assertEqual(len(rows), 1000)
        self.assertEqual(len({r["order_id"] for r in rows}), 1000)
        awbs = [r["awb"] for r in rows if r["awb"]]
        self.assertEqual(len(awbs), len(set(awbs)))
        names = {}
        prices = {"Cold Brew 6-pack": 540, "Beans 250g": 399, "Instant Coffee": 249}
        for r in rows:
            self.assertEqual(names.setdefault(r["customer_phone"], r["customer_name"]),
                             r["customer_name"])
            self.assertEqual(bool(r["awb"]), r["status"] != "packed")
            self.assertEqual(bool(r["courier"]), bool(r["awb"]))
            item, qty = r["items"].split(" x")
            subtotal = prices[item] * int(qty)
            self.assertEqual(int(r["total"]), subtotal + (49 if subtotal < 499 else 0))
        self.assertLess(len(names), len(rows))
        phones = {t["customer_phone"] for t in self.rows("tickets.csv")}
        self.assertTrue(phones < names.keys())

    def test_reproduce_and_protect(self):
        other = self.root / "second"
        generate(other)
        generate(other)
        for path in other.iterdir():
            self.assertEqual(path.read_bytes(), (self.root / path.name).read_bytes())
        path = other / "tickets.csv"
        path.write_text("unrelated")
        with self.assertRaises(FileExistsError):
            generate(other)
        self.assertEqual(path.read_text(), "unrelated")

    def test_reference(self):
        other = self.root / "earlier"
        ref = datetime(2026, 12, 1)
        generate(other, ref)
        with closing(connect(initialize(other))) as db:
            for row in db.execute("SELECT * FROM orders ORDER BY order_id"):
                self.assertLessEqual(row["created_at"], ref.isoformat())
                if row["order_id"] <= "DB10234" or row["status"] == "packed":
                    self.assertIsNone(row["shipped_at"])
                else:
                    self.assertLessEqual(row["created_at"], row["shipped_at"])
                    self.assertLessEqual(row["shipped_at"], ref.isoformat())
            self.assertFalse(db.execute("SELECT 1 FROM tickets WHERE created_at>?",
                                        (ref.isoformat(),)).fetchone())

    def test_refresh_and_constraints(self):
        db = self.database()
        initialize(self.root)
        self.assertEqual(db.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        self.assertFalse(db.execute("PRAGMA foreign_key_check").fetchall())
        self.assertEqual(db.execute("SELECT count(*) FROM orders").fetchone()[0], 1000)
        for sql in ["INSERT INTO orders SELECT * FROM orders LIMIT 1",
                    "INSERT INTO tickets SELECT * FROM tickets LIMIT 1",
                    "UPDATE orders SET status='lost'",
                    "UPDATE tickets SET status='unknown'",
                    "UPDATE tickets SET customer_phone='1111111111'",
                    "UPDATE orders SET shipped_at=created_at WHERE status='packed'",
                    "UPDATE orders SET shipped_at='2001-01-01' WHERE status='shipped'"]:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(sql)

    def test_rollback(self):
        db = self.database()
        path = self.root / "tickets.csv"
        path.write_text(path.read_text().replace("T501", "T9999").replace(
            "9876500033", "1234567890"))
        with self.assertRaises(sqlite3.IntegrityError):
            initialize(self.root)
        self.assertIsNotNone(get_ticket(db, "T501"))
        self.assertIsNone(get_ticket(db, "T9999"))
        self.assertEqual(len(open_tickets(db)), 182)

    def test_failed_first_import(self):
        path = self.root / "orders.csv"
        path.write_text(path.read_text().replace("Asha R", "Another", 1))
        with self.assertRaises(ValueError):
            initialize(self.root)
        with closing(connect(self.root / DB.name)) as db:
            self.assertFalse(db.execute("SELECT * FROM sqlite_master").fetchall())

    def test_missing_and_unrelated_database(self):
        path = self.root / DB.name
        with self.assertRaises(sqlite3.OperationalError):
            connect(path)
        self.assertFalse(path.exists())
        with closing(connect(path, create=True)) as db:
            db.execute("CREATE TABLE unrelated (id INTEGER)")
            with self.assertRaises(ValueError):
                initialize(self.root)
            db.execute("SELECT * FROM unrelated")

    def test_search(self):
        db = self.database()
        for key in [" 9876500011 ", "db10231", " DL883201 "]:
            rows = search_orders(db, key)
            self.assertEqual([r["order_id"] for r in rows], ["DB10233", "DB10231"])
            self.assertEqual(rows[0], latest_order(db, "9876500011"))
            self.assertIsNone(rows[0]["awb"])
            self.assertIsNone(delayed(rows[1], REFERENCE))

    def test_tie(self):
        db = self.database()
        db.execute("UPDATE orders SET created_at=? WHERE order_id=?",
                   ("2026-11-25T09:05:00", "DB10231"))
        self.assertEqual(customer_orders(db, "9876500011")[0]["order_id"], "DB10233")

    def test_invalid_and_parameterized(self):
        db = self.database()
        for key in ["", " ", None, [], 100, "unknown", "' OR 1=1 --"]:
            self.assertEqual(search_orders(db, key), [])
            self.assertIsNone(get_ticket(db, key))
        db.execute("UPDATE tickets SET message=? WHERE ticket_id=?",
                   ("O'Brien", "T501"))
        self.assertEqual(get_ticket(db, "T501")["ticket"]["message"], "O'Brien")

    def test_open_tickets(self):
        db = self.database()
        tickets = open_tickets(db, REFERENCE)
        self.assertEqual(len(tickets), 182)
        for info in tickets:
            self.assertEqual(info["ticket"]["status"], "open")
            phone = info["customer"]["customer_phone"]
            self.assertEqual(info["latest_order"], latest_order(db, phone))
        self.assertEqual(get_ticket(db, " t502 ")["latest_order"]["order_id"], "DB10234")
        info = get_ticket(db, "T510", REFERENCE)
        self.assertTrue(info["multiple"] and info["delayed"])
        phone = info["customer"]["customer_phone"]
        self.assertEqual(open_count(db, phone), 2)
        db.execute("UPDATE tickets SET status='closed' WHERE ticket_id='T510'")
        self.assertEqual(open_count(db, phone), 1)
        self.assertFalse(get_ticket(db, "T510")["multiple"])

    def test_no_order(self):
        db = self.database()
        db.execute("INSERT INTO customers VALUES ('0000000000','Test')")
        db.execute("UPDATE tickets SET customer_phone='0000000000' WHERE ticket_id='T501'")
        self.assertIsNone(get_ticket(db, "T501")["latest_order"])
        self.assertIn("order ID", suggested_reply(None))

    def test_delays(self):
        order = dict(status="shipped", shipped_at="2026-12-08T00:00:00")
        self.assertFalse(delayed(order, REFERENCE))
        self.assertTrue(delayed(order, REFERENCE + timedelta(seconds=1)))
        for status in ("delivered", "returned", "packed"):
            order["status"] = status
            self.assertFalse(delayed(order, REFERENCE + timedelta(days=10)))

    def test_templates(self):
        db = self.database()
        for oid, phrase in [("DB10231", "Delhivery (AWB DL883201)"),
                            ("DB10232", "marked delivered"), ("DB10233", "awaiting shipment"),
                            ("DB10234", "refund options")]:
            order = next(o for o in search_orders(db, oid) if o["order_id"] == oid)
            reply = suggested_reply(order)
            self.assertIn(phrase, reply)
            self.assertIn(oid, reply)
            self.assertNotIn("delay", reply)
            if oid == "DB10233":
                self.assertNotIn("AWB", reply)
        info = get_ticket(db, "T510", REFERENCE)
        self.assertIn("delay", suggested_reply(info["latest_order"], info["delayed"]))

    @patch("builtins.print")
    def test_cli(self, output):
        with patch("builtins.input", side_effect=["1", "dl883201", "2", "3",
                                                 "T501", "Edited", "q", " "]):
            run(self.database())
            output.assert_any_call("Final draft (not sent):", "Edited")
            self.assertEqual(edit_draft("Original"), "Original")
