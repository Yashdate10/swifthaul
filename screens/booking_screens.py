import streamlit as st
from utils.data import DRIVERS, BOOKINGS, SAVED_ROUTES
from utils.components import section_header, driver_card_html
from datetime import datetime, timedelta


# ─── Insurance ────────────────────────────────────────────────────────────────
def render_insurance():
    section_header("Insurance Add-On", "Protect your goods — simple, jargon-free coverage")

    plans = [
        {"name": "No Cover",      "price": "₹0",   "cover": "",               "popular": False,
         "color": "#64748B", "features": []},
        {"name": "Basic Cover",   "price": "₹49",  "cover": "Up to ₹10,000",  "popular": False,
         "color": "#3B82F6", "features": ["Covers damage in transit", "Claim in 48 hrs", "Basic packaging guarantee"]},
        {"name": "Premium Cover", "price": "₹149", "cover": "Up to ₹1,00,000","popular": True,
         "color": "#10B981", "features": ["Full transit cover", "Claim in 24 hrs", "Pickup & drop proof", "Dedicated claims agent"]},
    ]

    cols = st.columns(3, gap="medium")
    for col, plan in zip(cols, plans):
        pc = plan["color"]
        with col:
            with st.container(border=True):
                if plan["popular"]:
                    st.markdown(
                        "<span style='background:" + pc + "; color:#fff; border-radius:20px;"
                        "padding:3px 12px; font-size:0.71rem; font-weight:700;'>⭐ Most Popular</span>",
                        unsafe_allow_html=True
                    )
                    st.markdown("")
                st.markdown(
                    "<div class='hd-md'>" + plan["name"] + "</div>",
                    unsafe_allow_html=True
                )
                st.markdown(
                    "<div class='hd-xl' style='color:" + pc + "; margin:8px 0 4px 0;'>"
                    + plan["price"] + "</div>",
                    unsafe_allow_html=True
                )
                if plan["cover"]:
                    st.caption(plan["cover"])
                st.markdown("<br>", unsafe_allow_html=True)
                if plan["features"]:
                    for f in plan["features"]:
                        st.markdown(
                            "<div style='font-size:0.82rem; color:#94A3B8; padding:3px 0;'>"
                            "<span style='color:" + pc + "; font-weight:700;'>✓</span>  " + f + "</div>",
                            unsafe_allow_html=True
                        )
                else:
                    st.caption("No goods protection")
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Select " + plan["name"], key="ins_" + plan["name"]):
                    st.success("✅ " + plan["name"] + " added to your booking!")


# ─── Top Rated Filter ─────────────────────────────────────────────────────────
def render_top_rated():
    section_header("Top Rated Driver Filter", "Filter by rating — only the best")

    min_rating = st.slider("Minimum Driver Rating", 3.0, 5.0, 4.5, 0.1, key="trf_slider")
    filtered   = [d for d in DRIVERS if d["rating"] >= min_rating]

    st.caption(str(len(filtered)) + " of " + str(len(DRIVERS)) + " drivers match ≥ " + str(min_rating) + " ★")

    for d in filtered:
        col_card, col_btn = st.columns([5, 1])
        with col_card:
            st.markdown(driver_card_html(d), unsafe_allow_html=True)
        with col_btn:
            st.markdown("<div style='margin-top:30px;'></div>", unsafe_allow_html=True)
            if st.button("Book", key="trf_" + d["id"]):
                st.success("Booking confirmed with " + d["name"] + "!")

    if not filtered:
        st.warning("No drivers match. Try lowering the rating threshold.")


# ─── Time Slot Booking ────────────────────────────────────────────────────────
def render_timeslot():
    section_header("Time Slot Booking", "Choose your exact pickup window — SLA guaranteed")

    slots_avail = {
        "7:00 – 8:00 AM": 3,  "8:00 – 9:00 AM": 1,   "9:00 – 10:00 AM": 5,
        "10:00 – 11:00 AM": 7, "11:00 AM – 12:00 PM": 4,
        "2:00 – 3:00 PM": 2,  "3:00 – 4:00 PM": 6,   "4:00 – 5:00 PM": 8,
        "5:00 – 6:00 PM": 9,
    }

    col1, col2 = st.columns([1.1, 1], gap="large")
    with col1:
        pick_date = st.date_input("Pickup Date", datetime.today() + timedelta(days=1), key="ts_date")
        slot      = st.selectbox("Pickup Window", list(slots_avail.keys()), key="ts_slot")
        sla       = st.toggle("On-Time Guarantee (₹99 cashback if late)", value=True, key="ts_sla")
        if st.button("Confirm Slot →", key="ts_confirm"):
            st.success("✅ Slot " + slot + " on " + str(pick_date) + " confirmed!")

    with col2:
        avail = slots_avail.get(slot, 5)
        if avail > 5:
            ac, al = "#34D399", "High Availability"
        elif avail > 2:
            ac, al = "#FCD34D", "Limited Slots"
        else:
            ac, al = "#FB7185", "Almost Full"

        with st.container(border=True):
            st.caption("SELECTED WINDOW")
            st.markdown(
                "<div class='hd-lg' style='margin:4px 0;'>" + slot + "</div>",
                unsafe_allow_html=True
            )
            st.caption(str(pick_date))
            st.markdown(
                "<div style='display:flex; align-items:center; gap:8px; margin:10px 0;'>"
                "<div style='width:8px; height:8px; border-radius:50%; background:" + ac + ";'></div>"
                "<span style='font-size:0.82rem; color:" + ac + "; font-weight:600;'>"
                + str(avail) + " slots  ·  " + al + "</span></div>",
                unsafe_allow_html=True
            )
            if sla:
                st.success("💰 On-Time Guarantee Active — ₹99 cashback if late")


# ─── Repeat / Saved Jobs ──────────────────────────────────────────────────────
def render_repeat():
    section_header("Repeat & Saved Jobs", "Rebook past trips or launch saved routes instantly")

    st.markdown("**Recent Trips**")
    for b in BOOKINGS:
        col_card, col_btn = st.columns([5, 1])
        with col_card:
            with st.container(border=True):
                top, bottom = st.columns([3, 1])
                with top:
                    st.markdown(
                        "<span style='font-weight:700; color:#F1F5F9;'>" + b["from"] + "</span>"
                        "<span style='color:#3B82F6; margin:0 8px;'>→</span>"
                        "<span style='font-weight:700; color:#F1F5F9;'>" + b["to"] + "</span>",
                        unsafe_allow_html=True
                    )
                    st.caption(b["vehicle"] + "  ·  " + b["date"])
                with bottom:
                    c = "#34D399" if b["status"] == "Completed" else "#FB7185"
                    st.markdown(
                        "<p style='color:" + c + "; font-weight:600; font-size:0.82rem;"
                        "text-align:right; margin:0;'>● " + b["status"] + "</p>"
                        "<p style='color:#60A5FA; font-weight:700; text-align:right; margin:0;'>"
                        "₹" + str(b["amount"]) + "</p>",
                        unsafe_allow_html=True
                    )
        with col_btn:
            st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
            if b["status"] == "Completed":
                if st.button("Rebook", key="rb_" + b["id"]):
                    st.success("Booking initiated!")

    st.markdown("---")
    st.markdown("**📌 Saved Routes**")
    for s in SAVED_ROUTES:
        col_card, col_btn = st.columns([5, 1])
        with col_card:
            with st.container(border=True):
                st.markdown(
                    "<span style='color:#60A5FA; font-weight:700;'>" + s["label"] + "</span>",
                    unsafe_allow_html=True
                )
                st.caption(s["from"] + " → " + s["to"] + "  ·  Used " + str(s["count"]) + " times")
        with col_btn:
            st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
            if st.button("Book", key="sr_" + s["label"]):
                st.success("Booking initiated!")
