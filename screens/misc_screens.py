import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from utils.data import VENDORS, NOTIFICATIONS, DISPUTES
from utils.components import section_header, folium_map_html


# ─── Business Dashboard ───────────────────────────────────────────────────────
def render_dashboard():
    section_header("Business Dashboard", "Logistics analytics for SMEs — spend, performance & delay insights")

    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Monthly Spend",  "₹48,290", "↑ 12%")
    with c2: st.metric("Deliveries",     "142",      "94.4% success")
    with c3: st.metric("Avg Delay",      "8.2 min",  "↓ 2.1 min")
    with c4: st.metric("Active Drivers", "7",        "3 routes")

    col1, col2 = st.columns(2, gap="large")
    with col1:
        df = pd.DataFrame({
            "Month": ["Oct", "Nov", "Dec", "Jan", "Feb", "Mar"],
            "Spend": [32000, 37500, 41200, 44800, 43100, 48290],
        })
        st.markdown("**Monthly Spend Trend**")
        st.bar_chart(df.set_index("Month"), color="#3B82F6")
    with col2:
        df2 = pd.DataFrame({
            "Status":     ["On-Time", "Minor Delay", "Major Delay"],
            "Deliveries": [134, 6, 2],
        })
        st.markdown("**Delivery Performance**")
        st.bar_chart(df2.set_index("Status"), color="#10B981")


# ─── Membership Plans ─────────────────────────────────────────────────────────
def render_membership():
    section_header("Membership Plans", "Save more, get priority service & exclusive perks")

    plans = [
        {"name": "Free",     "price": "₹0/mo",     "color": "#64748B", "popular": False,
         "features": ["Pay-per-trip pricing", "Standard support", "Basic live tracking"]},
        {"name": "Pro",      "price": "₹499/mo",   "color": "#3B82F6", "popular": True,
         "features": ["10 free deliveries/month", "Priority support (<30 min)", "−10% on base fares",
                      "Assured drivers only", "Advanced analytics"]},
        {"name": "Business", "price": "₹1,499/mo", "color": "#8B5CF6", "popular": False,
         "features": ["50 deliveries/month", "Dedicated account manager", "Full analytics dashboard",
                      "API access", "Bulk route pricing", "SLA-backed delivery"]},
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
                st.markdown("<div class='hd-md'>" + plan["name"] + "</div>", unsafe_allow_html=True)
                st.markdown(
                    "<div class='hd-xl' style='color:" + pc + "; margin:8px 0 14px 0;'>"
                    + plan["price"] + "</div>",
                    unsafe_allow_html=True
                )
                for feat in plan["features"]:
                    st.markdown(
                        "<div style='font-size:0.82rem; color:#94A3B8; padding:3px 0;'>"
                        "<span style='color:" + pc + "; font-weight:700;'>✓</span>  " + feat + "</div>",
                        unsafe_allow_html=True
                    )
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Choose " + plan["name"], key="mp_" + plan["name"]):
                    st.success("✅ " + plan["name"] + " plan selected!")


# ─── Multi-Stop Planner ───────────────────────────────────────────────────────
def render_multistop():
    section_header("Multi-Stop Delivery Planner", "Add multiple pickup/drop points — route auto-optimized")

    if "stops" not in st.session_state:
        st.session_state.stops = ["", ""]

    col1, col2 = st.columns([1.1, 1.2], gap="large")
    with col1:
        for i in range(len(st.session_state.stops)):
            if i == 0:
                lbl = "📍 Pickup"
            elif i == len(st.session_state.stops) - 1:
                lbl = "🏁 Final Drop"
            else:
                lbl = "🔵 Drop " + str(i)
            st.session_state.stops[i] = st.text_input(
                lbl, value=st.session_state.stops[i],
                key="ms_" + str(i), placeholder="Address " + str(i + 1) + "..."
            )

        ca, cb = st.columns(2)
        with ca:
            if st.button("+ Add Stop", key="ms_add"):
                st.session_state.stops.append("")
                st.rerun()
        with cb:
            if st.button("Optimize Route →", key="ms_opt"):
                st.success("Route optimized! Est. 23.4 km · ₹512 total")

        n = max(0, len(st.session_state.stops) - 1)
        st.markdown("---")
        with st.container(border=True):
            r1a, r1b = st.columns(2)
            r1a.caption("Base Fare")
            r1b.markdown("₹249")
            r2a, r2b = st.columns(2)
            r2a.caption("Extra Stops ×" + str(n))
            r2b.markdown("₹" + str(n * 149))
            r3a, r3b = st.columns(2)
            r3a.markdown("**Estimated Total**")
            r3b.markdown(
                "<span style='color:#3B82F6; font-weight:700; font-size:1rem;'>"
                "₹" + str(249 + n * 149) + "</span>",
                unsafe_allow_html=True
            )

    with col2:
        multi_map = folium_map_html(
            center_lat=18.5204, center_lng=73.8567, zoom=12,
            markers=[
                {"lat": 18.5362, "lng": 73.8946, "popup": "Stop 1 — Koregaon Park", "color": "green"},
                {"lat": 18.5314, "lng": 73.8446, "popup": "Stop 2 — Deccan",        "color": "amber"},
                {"lat": 18.5679, "lng": 73.9143, "popup": "Final Drop — Viman Nagar","color": "red"},
            ]
        )
        components.html(multi_map, height=380, scrolling=False)


# ─── Notifications ────────────────────────────────────────────────────────────
def render_notifications():
    section_header("Smart Notifications", "Stay informed at every trip milestone")

    tags    = ["All", "Trip", "Payment", "Promo"]
    filter_ = st.radio("Filter", tags, horizontal=True, key="notif_filter")
    shown   = NOTIFICATIONS if filter_ == "All" else [n for n in NOTIFICATIONS if n["tag"] == filter_]

    for n in shown:
        with st.container(border=True):
            ic, body, tag_col = st.columns([0.06, 0.78, 0.16])
            with ic:
                st.markdown(
                    "<div style='font-size:1.3rem; margin-top:4px;'>" + n["icon"] + "</div>",
                    unsafe_allow_html=True
                )
            with body:
                st.markdown(
                    "<div style='font-size:0.87rem; color:#F1F5F9;'>" + n["msg"] + "</div>",
                    unsafe_allow_html=True
                )
                st.caption(n["time"])
            with tag_col:
                st.caption(n["tag"])

    st.markdown("---")
    st.markdown("**Notification Preferences**")
    c1, c2 = st.columns(2)
    with c1:
        st.toggle("Driver Assigned",    value=True,  key="np1")
        st.toggle("Reached Pickup",     value=True,  key="np2")
        st.toggle("In Transit",         value=True,  key="np3")
    with c2:
        st.toggle("Delivery Done",      value=True,  key="np4")
        st.toggle("Cashback & Offers",  value=False, key="np5")
        st.toggle("Support Replies",    value=True,  key="np6")


# ─── Vendor Marketplace ───────────────────────────────────────────────────────
def render_vendors():
    section_header("Vendor Marketplace", "Compare packers & movers — full transparency, real reviews")

    sort_by = st.radio("Sort by", ["Rating", "Price: Low to High", "Most Reviews"],
                       horizontal=True, key="vm_sort")
    if sort_by == "Rating":
        sorted_v = sorted(VENDORS, key=lambda x: -x["rating"])
    elif sort_by == "Price: Low to High":
        sorted_v = sorted(VENDORS, key=lambda x: x["price"])
    else:
        sorted_v = sorted(VENDORS, key=lambda x: -x["reviews"])

    for v in sorted_v:
        col_card, col_btn = st.columns([5, 1])
        with col_card:
            with st.container(border=True):
                h_left, h_right = st.columns([3, 1])
                with h_left:
                    st.markdown(
                        "<p style='font-weight:700; color:#F1F5F9; font-size:0.97rem; margin:0 0 2px 0;'>"
                        + v["name"] + "</p>",
                        unsafe_allow_html=True
                    )
                with h_right:
                    if v["badge"] == "Top Rated":
                        st.markdown(
                            "<p style='color:#FCD34D; font-size:0.78rem; font-weight:700;"
                            "margin:0; text-align:right;'>🏅 Top Rated</p>",
                            unsafe_allow_html=True
                        )
                    elif v["badge"] == "Verified":
                        st.markdown(
                            "<p style='color:#34D399; font-size:0.78rem; font-weight:700;"
                            "margin:0; text-align:right;'>✔ Verified</p>",
                            unsafe_allow_html=True
                        )
                st.caption("Specialty: " + v["specialty"] + "   ·   Since " + v["since"])
                rc = "#34D399" if v["rating"] >= 4.5 else "#FCD34D"
                s1, s2, s3 = st.columns(3)
                with s1:
                    st.markdown(
                        "<span style='color:" + rc + "; font-weight:700; font-size:0.9rem;'>"
                        "★ " + str(v["rating"]) + "</span>",
                        unsafe_allow_html=True
                    )
                with s2:
                    st.caption(str(v["reviews"]) + " reviews")
                with s3:
                    st.markdown(
                        "<span style='color:#60A5FA; font-weight:700; font-size:0.9rem;'>"
                        "₹" + str(v["price"]) + "</span>",
                        unsafe_allow_html=True
                    )
        with col_btn:
            st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
            if st.button("Book", key="vm_" + v["name"]):
                st.success("Request sent to " + v["name"] + "!")


# ─── Dispute Resolution ───────────────────────────────────────────────────────
def render_dispute():
    section_header("Dispute Resolution Center", "Upload proof, track claims, get fair compensation")

    tab1, tab2 = st.tabs(["📂  Active Disputes", "➕  Raise New Dispute"])

    with tab1:
        for d in DISPUTES:
            with st.container(border=True):
                top_l, top_r = st.columns([3, 1])
                with top_l:
                    st.markdown("<strong>" + d["id"] + "</strong>", unsafe_allow_html=True)
                with top_r:
                    color_map = {"Approved": "#34D399", "Under Review": "#FCD34D", "Open": "#FB7185"}
                    c = color_map.get(d["status"], "#94A3B8")
                    st.markdown(
                        "<p style='color:" + c + "; font-weight:700; font-size:0.8rem;"
                        "text-align:right; margin:0;'>● " + d["status"] + "</p>",
                        unsafe_allow_html=True
                    )
                st.write(d["issue"])
                i1, i2, i3 = st.columns(3)
                i1.caption("📅 " + d["date"])
                i2.caption("📸 " + d["proof"])
                with i3:
                    st.markdown(
                        "<span style='color:#60A5FA; font-weight:700;'>₹" + str(d["amount"]) + "</span>",
                        unsafe_allow_html=True
                    )

    with tab2:
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.text_input("Booking ID", placeholder="e.g. BK-8821", key="dr_bid")
            st.selectbox("Dispute Type",
                         ["Damaged Goods", "Overcharging", "Missing Items",
                          "Driver Misconduct", "Delay Compensation"],
                         key="dr_type")
            st.number_input("Claim Amount (₹)", 0, 100000, 0, 100, key="dr_amt")
            st.text_area("Describe the Issue", height=100, key="dr_desc")
        with c2:
            st.file_uploader("Damage Photos", type=["jpg", "png", "jpeg"],
                             accept_multiple_files=True, key="dr_photos")
            st.file_uploader("Supporting Documents", type=["jpg", "png", "pdf"],
                             accept_multiple_files=True, key="dr_docs")
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Submit Dispute →", key="dr_submit"):
                st.success("Dispute DSP-108 raised! Review begins within 24 hours.")
