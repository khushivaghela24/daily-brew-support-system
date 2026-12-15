"""Offline support console for fictional Daily Brew orders."""
import sqlite3
from contextlib import closing

from services.database import connect
from services.order_service import delayed, search_orders
from services.reply_service import suggested_reply
from services.ticket_service import get_ticket, open_count, open_tickets


def show_order(order, label):
    if not order:
        print("No order on file.")
        return
    print(f"{label} {order['order_id']} | {order['created_at']} | {order['status']} "
          f"| {order['items']} | INR {order['total']} | PIN {order['pincode']}")
    if order["courier"] or order["awb"]:
        print("  Courier", order["courier"] or "-", "| AWB", order["awb"] or "-")
    if order["shipped_at"]:
        print("  Shipped", order["shipped_at"])
    flag = delayed(order)
    if flag:
        print("  ALERT: Shipment overdue (>7 days)")
    elif flag is None:
        print("  Shipment date unknown. Delay unavailable.")


def show_customer(customer, count):
    print(customer["customer_name"], customer["customer_phone"],
          "| Open tickets", count, "ALERT: Multiple open tickets" if count > 1 else "")


def show_ticket(info):
    ticket = info["ticket"]
    print("\n", ticket["ticket_id"], ticket["status"], ticket["created_at"],
          ticket["channel"], ticket["message"])
    show_customer(info["customer"], info["open_count"])
    show_order(info["latest_order"], "Latest")


def edit_draft(reply):
    print("Suggested reply:", reply)
    draft = input("Enter revised reply or press Enter to keep it: ").strip() or reply
    print("Final draft (not sent):", draft)
    return draft


def run(db):
    print("Daily Brew | Synthetic demo | Drafts only")
    while True:
        action = input("\n1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > ")
        action = action.strip().lower()
        if action == "q":
            return
        if action == "1":
            orders = search_orders(db, input("Phone, order ID or AWB: "))
            if not orders:
                print("No matching orders. Check the identifier.")
                continue
            show_customer(orders[0], open_count(db, orders[0]["customer_phone"]))
            for i, order in enumerate(orders):
                show_order(order, "Latest" if i == 0 else "Earlier")
        elif action == "2":
            tickets = open_tickets(db)
            print(len(tickets), "open tickets")
            for info in tickets:
                show_ticket(info)
        elif action == "3":
            info = get_ticket(db, input("Ticket ID: "))
            if info:
                show_ticket(info)
                edit_draft(suggested_reply(info["latest_order"], info["delayed"]))
            else:
                print("Ticket not found.")
        else:
            print("Choose 1, 2, 3 or Q.")


if __name__ == "__main__":
    try:
        with closing(connect()) as connection:
            run(connection)
    except sqlite3.Error as error:
        raise SystemExit(f"Database unavailable ({error}). Run python -m scripts.init_database")
    except (EOFError, KeyboardInterrupt):
        print("\nExiting without sending.")
