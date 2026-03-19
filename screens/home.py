import streamlit as st
from datetime import datetime
from utils.data import VEHICLES
from utils.components import section_header


def render():
    # ── Hero ──────────────────────────────────────────────────────────────
    st.markdown(
        "<div style='background:linear-gradient(135deg,#0D1221 0%,#0F172A 50%,#0D1221 100%);"
        "border:1px solid rgba(59,130,246,0.15); border-radius:20px;"
        "padding:40px 36px; margin-bottom:24px;'>"
        "<div style='display:inline-flex; align-items:center; gap:6px;"
        "background:rgba(59,130,246,0.1); border:1px solid rgba(59,130,246,0.2);"
        "color:#60A5FA; border-radius:20px; padding:4px 12px;"
        "font-size:0.75rem; font-weight:700; letter-spacing:0.05em; margin-bottom:16px;'>"
        "● LIVE · 2,841 DRIVERS ACTIVE</div>"
        "<div class='hd-2xl' style='line-height:1.2; margin-bottom:10px;'>"
        "Move Anything,<br><span class='clr-blue'>Anywhere.</span></div>"
        "<div style='font-size:0.92rem; color:#64748B; max-width:500px;'>"
        "Transparent pricing, verified drivers, real-time tracking.</div>"
        "</div>",
        unsafe_allow_html=True
    )

    # ── Stats ─────────────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Deliveries Today", "18,492", "↑ 8%")
    with c2: st.metric("Active Drivers",   "2,841",  "↑ 12%")
    with c3: st.metric("Platform Rating",  "4.7 ★",  "2L+ trips")
    with c4: st.metric("On-Time Rate",     "94.2%",  "Last 30 days")

    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

    # ── Booking form + Live estimate ──────────────────────────────────────
    col_form, col_aside = st.columns([1.35, 1], gap="large")

    with col_form:
        with st.container(border=True):
            st.markdown("<div class='hd-md' style='margin-bottom:4px;'>📦  New Booking</div>",
                        unsafe_allow_html=True)
            st.text_input("Pickup Location", placeholder="e.g. Koregaon Park, Pune", key="home_pickup")
            st.text_input("Drop Location",   placeholder="e.g. Viman Nagar, Pune",   key="home_drop")
            dc, vc = st.columns(2)
            with dc:
                st.date_input("Date", datetime.today(), key="home_date")
            with vc:
                vehicle = st.selectbox("Vehicle Type", list(VEHICLES.keys()), key="home_vehicle")

            s1, s2 = st.columns(2)
            with s1:
                assured = st.toggle("🛡️ Assured Service", value=False, key="home_assured")
            with s2:
                st.toggle("🏆 Top Rated Only", value=False, key="home_top")

            st.multiselect(
                "Smart Instructions (optional)",
                ["Narrow street", "Call before arrival", "Fragile items",
                 "No elevator", "Urgent delivery", "Heavy goods"],
                key="home_instr"
            )
            if st.button("Find Drivers & Get Quote →", key="home_find"):
                with st.spinner("Searching nearby drivers..."):
                    import time; time.sleep(1)
                st.success("✅  4 drivers found! Use the sidebar to go to Driver Transparency.")

    with col_aside:
        v           = VEHICLES[vehicle]
        dist_charge = int(v["per_km"] * 10)
        loading     = 50
        assured_fee = 99 if assured else 0
        subtotal    = v["base"] + dist_charge + loading + assured_fee
        gst         = int(subtotal * 0.05)
        total       = subtotal + gst

        with st.container(border=True):
            st.markdown("<div style='font-size:0.72rem; font-weight:700; color:#64748B;"
                        "text-transform:uppercase; letter-spacing:0.07em; margin-bottom:10px;'>"
                        "Live Estimate</div>", unsafe_allow_html=True)

            vh_l, vh_r = st.columns([1, 3])
            with vh_l:
                st.markdown(f"<div style='font-size:2rem;'>{v['icon']}</div>", unsafe_allow_html=True)
            with vh_r:
                st.markdown(f"<div class='hd-sm'>{vehicle}</div>"
                            f"<div class='clr-muted' style='font-size:0.78rem;'>{v['capacity']}</div>",
                            unsafe_allow_html=True)
            st.markdown("---")

            fare_rows = [
                ("Base fare",                         f"₹{v['base']}"),
                (f"Distance (10 km × ₹{v['per_km']})", f"₹{dist_charge}"),
                ("Loading / Unloading",               f"₹{loading}"),
            ]
            if assured:
                fare_rows.append(("Assured Service", "₹99"))
            fare_rows.append(("GST (5%)", f"₹{gst}"))

            for label, val in fare_rows:
                rl, rr = st.columns([2, 1])
                rl.caption(label)
                rr.markdown(f"<span style='font-size:0.85rem; color:#F1F5F9;'>{val}</span>",
                            unsafe_allow_html=True)

            st.markdown("---")
            tl, tr = st.columns([2, 1])
            tl.markdown("**Total Payable**")
            tr.markdown(f"<span class='price-accent' style='font-size:1.05rem;'>₹{total}</span>",
                        unsafe_allow_html=True)

            st.markdown(
                "<div style='background:rgba(16,185,129,0.07); border:1px solid rgba(16,185,129,0.18);"
                "border-radius:8px; padding:9px 14px; margin-top:10px;"
                "font-size:0.79rem; font-weight:600; color:#34D399; text-align:center;'>"
                "🔒  Price Locked — No Surprise Charges</div>",
                unsafe_allow_html=True
            )

        if assured:
            with st.container(border=True):
                st.markdown("<div style='font-size:0.8rem; font-weight:700; color:#60A5FA;"
                            "margin-bottom:8px;'>🛡️  Assured Includes</div>",
                            unsafe_allow_html=True)
                for feat in ["Verified & trained driver", "Enhanced packaging standards",
                             "Support response < 30 mins", "On-time SLA or ₹99 cashback"]:
                    st.markdown(f"<div style='font-size:0.79rem; color:#94A3B8; padding:2px 0;'>"
                                f"✓  {feat}</div>", unsafe_allow_html=True)

    # ── Feature navigation cards ──────────────────────────────────────────
    st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='hd-md' style='margin-bottom:4px;'>Explore Features</div>"
        "<div style='font-size:0.83rem; color:#64748B; margin-bottom:18px;'>"
        "Click any card to jump directly to that screen</div>",
        unsafe_allow_html=True
    )

    FEATURE_CARDS = [
        ("👤", "Driver Transparency",  "Know your driver before booking",    "#3B82F6", "👤  Driver Transparency"),
        ("💰", "Price Lock",           "Upfront fare, no hidden charges",    "#10B981", "💰  Price Lock"),
        ("📦", "Load Estimator",       "Smart vehicle recommendation",       "#8B5CF6", "📦  Load Estimator"),
        ("📍", "Live Tracking",        "Real-time map with ETA updates",     "#06B6D4", "📍  Live Tracking"),
        ("🛡️", "Insurance Add-On",     "Verified drivers + SLA guarantee",   "#F59E0B", "🛡️  Insurance Add-On"),
        ("📊", "Business Dashboard",   "Analytics for SME logistics",        "#F43F5E", "📊  Business Dashboard"),
        ("🎯", "Membership Plans",     "Save more with subscriptions",       "#3B82F6", "🎯  Membership Plans"),
        ("🚨", "Dispute Center",       "Fair, transparent claim resolution", "#10B981", "🚨  Dispute Resolution"),
    ]

    for row_items in [FEATURE_CARDS[:4], FEATURE_CARDS[4:]]:
        cols = st.columns(4)
        for col, (icon, name, desc, color, nav_key) in zip(cols, row_items):
            with col:
                st.markdown(
                    "<div style='background:#0D1221; border:1px solid rgba(255,255,255,0.07);"
                    "border-radius:14px; padding:16px; margin-bottom:10px;'>"
                    f"<div style='width:36px; height:36px; border-radius:10px;"
                    f"background:{color}18; border:1px solid {color}30;"
                    f"display:flex; align-items:center; justify-content:center;"
                    f"font-size:1.1rem; margin-bottom:10px;'>{icon}</div>"
                    f"<div class='hd-sm' style='margin-bottom:4px;'>{name}</div>"
                    f"<div style='font-size:0.74rem; color:#64748B;'>{desc}</div>"
                    "</div>",
                    unsafe_allow_html=True
                )
                if st.button("Open →", key=f"feat_{name}"):
                    st.session_state["nav_target"] = nav_key
                    st.rerun()