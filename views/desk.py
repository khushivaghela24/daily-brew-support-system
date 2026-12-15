"""Read-only support desk and session-local reply editor."""
import sqlite3
from collections import Counter
from contextlib import closing
from datetime import datetime

import streamlit as st

from services import database, order_service, ticket_service
from services.reply_service import suggested_reply

PAGE_SIZE = 10
STATUS_COLORS = {"packed": "orange", "shipped": "blue",
                 "delivered": "green", "returned": "red"}


def overview(db, queue, now):
    orders = db.execute("SELECT status, shipped_at FROM orders").fetchall()
    counts = Counter(row["status"] for row in orders)
    ages = Counter(order_service.delayed(row, now) for row in orders)
    multiple = {t["customer"]["customer_phone"] for t in queue if t["multiple"]}
    customers = db.execute("SELECT count(*) FROM customers").fetchone()[0]
    closed = db.execute("SELECT count(*) FROM tickets WHERE status='closed'").fetchone()[0]
    metrics = {
        "Orders": len(orders), "Customers": customers,
        "Open tickets": len(queue), "Closed tickets": closed,
        "Delayed shipments": ages[True], "2+ open tickets": len(multiple),
    }
    icons = ("package_2", "group", "inbox", "task_alt", "local_shipping", "flag")
    with st.container(key="overview"):
        for icon, (label, number) in zip(icons, metrics.items()):
            st.metric(f":material/{icon}: {label}", f"{number:,}", border=True)
    with st.container(horizontal=True, vertical_alignment="center"):
        st.markdown("**Order status**", width="content")
        for stage, color in STATUS_COLORS.items():
            st.badge(f"{stage.title()}  {counts[stage]}", color=color)
        st.badge(f"Shipped with unknown age  {ages[None]}", color="gray")
    st.caption("“2+ open tickets” counts customers. Delays exceed "
               f"7 days since shipment and change over time · {now:%d %b %Y, %H:%M} IST")


def customer(person, count):
    with st.container(horizontal=True, vertical_alignment="center"):
        st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
        label = "open ticket" if count == 1 else "open tickets"
        st.badge(f"{count} {label}", color="orange" if count > 1 else "gray",
                 icon=":material/flag:" if count > 1 else None)


def order_card(order, late):
    with st.container(border=True, gap="xxsmall"):
        with st.container(horizontal=True, vertical_alignment="center"):
            st.markdown(":material/inventory_2: **Latest order**", width="content")
            st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
        st.text(f"{order['order_id']}   ·   {order['created_at']}")
        st.text(f"{order['items']}   ·   ₹{order['total']:,}")
        st.text(f"Courier   {order['courier'] or '—'}   ·   AWB   {order['awb'] or '—'}")
        if order["shipped_at"]:
            st.text(f"Shipped   {order['shipped_at']}")
        shipment_alert(order, late)


def shipment_alert(order, late):
    if late:
        st.warning("Delayed shipment · More than seven days in transit",
                   icon=":material/schedule:")
    elif late is None:
        st.warning("Shipment time missing · Delay unknown")
    elif order["status"] == "shipped":
        st.caption("Within seven days of shipment")


def search(db, now):
    with st.form("lookup"):
        st.subheader("Find a customer", anchor=False)
        st.caption("Enter one complete identifier to see the customer's full order history.")
        field, action = st.columns([4, 1], vertical_alignment="bottom")
        value = field.text_input("Customer phone, order ID or AWB",
                                 placeholder="Phone number, order ID or tracking number")
        if action.form_submit_button("Find orders", type="primary", width="stretch",
                                     icon=":material/search:"):
            st.session_state.lookup_value = value.strip()
    key = st.session_state.get("lookup_value")
    if key is None:
        return
    if not order_service.normalize(key):
        st.info("Enter a phone number, order ID or AWB using letters and digits.")
        return
    orders = order_service.search_orders(db, key)
    if not orders:
        st.info("No orders found. Check the identifier and try again.",
                icon=":material/search_off:")
        return
    customer(orders[0], ticket_service.open_count(db, orders[0]["customer_phone"]))
    st.caption(f"{len(orders)} orders · Newest first")
    order_card(orders[0], order_service.delayed(orders[0], now))
    if len(orders) > 1:
        st.subheader("Earlier orders", anchor=False)
        with st.container(key="order_history", border=True):
            for order in orders[1:]:
                with st.container(horizontal=True, vertical_alignment="center"):
                    st.text(order["order_id"], width="content")
                    st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
                    st.text(order["created_at"], width="content")
                    st.text(f"{order['items']} · ₹{order['total']:,}", width="content")
                    st.text(f"Courier {order['courier'] or '—'} · AWB {order['awb'] or '—'}",
                            width="content")
                    if order["shipped_at"]:
                        st.text(f"Shipped {order['shipped_at']}", width="content")
                    shipment_alert(order, order_service.delayed(order, now))


def save_draft(identifier, widget):
    st.session_state.drafts[identifier] = st.session_state[widget]


def editor(item):
    identifier = item["ticket"]["ticket_id"]
    original = suggested_reply(item["latest_order"], item["delayed"])
    drafts = st.session_state.setdefault("drafts", {})
    widget = f"reply_{identifier}"
    drafts.setdefault(identifier, original)
    st.subheader(":material/edit_note: Suggested reply", anchor=False)
    controls = st.container(horizontal=True, vertical_alignment="center")
    if controls.button("Reset to suggestion", icon=":material/refresh:"):
        drafts[identifier] = original
        st.session_state[widget] = original
    if widget not in st.session_state:
        st.session_state[widget] = drafts[identifier]
    draft = st.text_area("Reply draft · Not sent", key=widget, height=116,
                         on_change=save_draft, args=(identifier, widget))
    controls.download_button("Download draft", draft, file_name=f"{identifier}.txt",
                             mime="text/plain", disabled=not draft.strip(),
                             type="primary", icon=":material/download:")
    st.caption("Downloading saves a text file. No message is sent.")


def status(item):
    return (item["latest_order"] or {}).get("status", "No order")


def queue_view(queue):
    left, middle, right = st.columns(3)
    query = left.text_input("Ticket ID", placeholder="Search tickets",
                            icon=":material/search:").strip().upper()
    stage = middle.selectbox("Latest order status", ["All"] + sorted(
        {status(t) for t in queue}))
    channel = right.selectbox("Channel", ["All"] + sorted(
        {t["ticket"]["channel"] for t in queue}))
    first, second = st.columns(2)
    late = first.checkbox("Delayed shipments only")
    multiple = second.checkbox("Multiple open tickets only")
    matches = [
        t for t in queue
        if query in t["ticket"]["ticket_id"].upper()
        and stage in ("All", status(t))
        and channel in ("All", t["ticket"]["channel"])
        and (not late or t["delayed"])
        and (not multiple or t["multiple"])
    ]
    if not matches:
        st.info("No open tickets match. Try clearing a filter.", icon=":material/filter_alt_off:")
        return
    pages = (len(matches) + PAGE_SIZE - 1) // PAGE_SIZE
    filters = (query, stage, channel, late, multiple)
    if st.session_state.get("filters") != filters:
        st.session_state.filters = filters
        st.session_state.queue_page = 1
    nav, detail = st.columns([1, 2], gap="small")
    with nav.container(border=True, key="queue"):
        page = st.selectbox(f"{len(matches)} tickets · Page", range(1, pages + 1),
                            key="queue_page", format_func=lambda p: f"{p} of {pages}")
        batch = matches[(page - 1) * PAGE_SIZE:page * PAGE_SIZE]
        by_id = {t["ticket"]["ticket_id"]: t for t in batch}
        selected = st.radio("Select ticket", list(by_id), width="stretch",
                            format_func=lambda k: ticket_label(by_id[k]))
    with detail.container(border=True, key="details"):
        item = by_id[selected]
        ticket = item["ticket"]
        st.text(f"{selected}   ·   {ticket['channel']}   ·   {ticket['created_at']}")
        customer(item["customer"], item["open_count"])
        with st.container(key="message"):
            st.caption(":material/chat_bubble: Customer message")
            st.text(ticket["message"])
        if item["latest_order"]:
            order_card(item["latest_order"], item["delayed"])
        else:
            st.info("No order on file.")
        with st.container(key="editor"):
            editor(item)


def ticket_label(item):
    ticket = item["ticket"]
    flags = []
    if item["delayed"]:
        flags.append(":red[Delayed]")
    if item["multiple"]:
        flags.append(":orange[Multiple tickets]")
    summary = [ticket["channel"].title(), status(item).title(), *flags]
    return (f"**{ticket['ticket_id']}** · {item['customer']['customer_name']}  \n"
            + " · ".join(summary))


def render():
    st.title("Support Desk", anchor=False)
    st.info("Order and ticket workspace · Synthetic demonstration data · No replies are sent.",
            icon=":material/database:")
    if not database.DB.is_file():
        st.warning("Support database missing. Initialize it from the project folder.")
        st.code("python -m scripts.init_database", language="shell")
        return
    try:
        with closing(database.connect(database.DB)) as db:
            now = datetime.now(order_service.IST)
            queue = ticket_service.open_tickets(db, now)
            overview(db, queue, now)
            tickets, orders = st.tabs([":material/inbox: Open tickets",
                                       ":material/search: Customer orders"])
            with orders:
                search(db, now)
            with tickets:
                queue_view(queue)
    except (sqlite3.Error, ValueError, OSError, KeyError, TypeError):
        st.error("Could not read the support snapshot. Check the database and try again.")
