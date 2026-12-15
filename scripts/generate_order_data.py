"""Generate fictional demo data only. All timestamps are local Indian time."""
import argparse
import csv
import io
import random
from datetime import datetime, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
REFERENCE = datetime(2026, 12, 15)
ORDERS = '''order_id,customer_phone,customer_name,created_at,status,courier,awb,pincode,items,total
DB10231,9876500011,Asha R,2026-11-20T10:12:00,shipped,Delhivery,DL883201,560034,"Cold Brew 6-pack x1",540
DB10232,9876500022,Rohit K,2026-11-21T14:40:00,delivered,BlueDart,BD772110,400050,"Beans 250g x2",798
DB10233,9876500011,Asha R,2026-11-25T09:05:00,packed,,,560034,"Instant Coffee x3",747
DB10234,9876500033,Meera S,2026-11-18T18:22:00,returned,Delhivery,DL883355,110017,"Cold Brew 6-pack x1",540
'''
TICKETS = '''ticket_id,customer_phone,created_at,channel,message,status
T501,9876500011,2026-11-26T11:00:00,whatsapp,"where is my order??",open
T502,9876500033,2026-11-26T12:30:00,email,"I never got my coffee, refund please",open
'''
PRODUCTS = [("Cold Brew 6-pack", 540), ("Beans 250g", 399),
            ("Instant Coffee", 249)]
MESSAGES = {
    "packed": ["When will it ship?", "Can I change the delivery address?"],
    "shipped": ["Can you check my tracking?", "Is there a delivery update?"],
    "delivered": ["Marked delivered but I can't find it.", "Can I get an invoice?"],
    "returned": ["Why was my parcel returned?", "What are my refund options?"],
}


def generate(directory=DATA, reference=REFERENCE):
    """Write the fixed samples and seeded records, protecting existing files."""
    if reference.tzinfo or reference < datetime(2026, 11, 26, 12, 30):
        raise ValueError("Use local time at or after the last sample ticket.")
    rng = random.Random(10231)
    orders, tickets, dates = io.StringIO(), io.StringIO(), io.StringIO()
    orders.write(ORDERS)
    tickets.write(TICKETS)
    dates.write("order_id,shipped_at\n")
    order, ticket, shipment = [
        csv.writer(stream, lineterminator="\n").writerow
        for stream in (orders, tickets, dates)
    ]
    names = "Diya Neha Aman Raj Isha Kavya Arjun Dev Mira Ravi Nila Jay".split()
    pins = "560034 400050 110017 380015 600020 411004 700019 500081".split()
    customers = [
        (f"90000{i:05}", f"{names[i % 12]} {chr(65 + i // 12)}", rng.choice(pins))
        for i in range(300)
    ]
    latest = {}
    for i in range(996):
        phone, name, pin = customers[i] if i < 300 else rng.choice(customers)
        oid = f"DB{10235 + i}"
        status = rng.choices(list(MESSAGES), [8, 17, 68, 7])[0]
        courier = awb = ""
        if status == "packed":
            created = reference - timedelta(minutes=rng.randint(120, 2880))
        else:
            courier, prefix = rng.choice([("BlueDart", "BD"), ("Delhivery", "DL")])
            awb = f"{prefix}{510000 + i}"
            low, high = {"shipped": (2, 264), "delivered": (72, 2160),
                         "returned": (168, 2160)}[status]
            shipped = reference - timedelta(hours=rng.randint(low, high))
            created = shipped - timedelta(minutes=rng.randint(90, 2880))
            shipment([oid, shipped.isoformat(timespec="seconds")])
        product, price = rng.choice(PRODUCTS)
        qty = rng.randint(1, 3)
        subtotal = qty * price
        total = subtotal + (49 if subtotal < 499 else 0)
        order([oid, phone, name, created.isoformat(timespec="seconds"), status,
               courier, awb, pin, f"{product} x{qty}", total])
        latest[phone] = max(latest.get(phone, ()), (created, oid, status))

    number = 503
    for i, (phone, (_, _, status)) in enumerate(latest.items()):
        if i % 3 == 0:
            continue
        for j in range(2 if i % 5 == 0 else 1):
            when = reference - timedelta(minutes=rng.randint(1, 100))
            ticket([f"T{number}", phone, when.isoformat(timespec="seconds"),
                    rng.choice(["email", "whatsapp"]), MESSAGES[status][j],
                    "closed" if i % 4 == 0 else "open"])
            number += 1

    directory.mkdir(parents=True, exist_ok=True)
    pending = {}
    for filename, stream in [("orders.csv", orders), ("tickets.csv", tickets),
                             ("shipment_dates.csv", dates)]:
        path = directory / filename
        if path.exists():
            if path.read_text(encoding="utf-8") != stream.getvalue():
                raise FileExistsError(f"{path} differs. Use a fresh --directory.")
        else:
            pending[path] = stream.getvalue()
    for path, content in pending.items():
        with path.open("x", encoding="utf-8", newline="") as output:
            output.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=datetime.fromisoformat, default=REFERENCE)
    parser.add_argument("--directory", type=Path, default=DATA)
    args = parser.parse_args()
    try:
        generate(args.directory, args.reference)
        print("Synthetic demo CSVs ready in", args.directory)
    except (OSError, ValueError) as error:
        parser.error(str(error))
