import streamlit as st
from utils.data import VEHICLES
from utils.components import section_header

def render():
    section_header("Price Lock & Breakdown", "What you see is what you pay — guaranteed at booking")

    col1, col2 = st.columns([1.1, 1], gap="large")

    with col1:
        veh     = st.selectbox("Vehicle", list(VEHICLES.keys()), key="pl_veh")
        dist    = st.slider("Estimated Distance (km)", 1, 100, 15, key="pl_dist")
        loading = st.toggle("Loading / Unloading Service", value=True, key="pl_load")
        assured = st.toggle("Assured Service (+₹99)", value=False, key="pl_assured")

        v      = VEHICLES[veh]
        base   = v["base"]
        dist_f = round(dist * v["per_km"])
        load_f = 100 if loading else 0
        ass_f  = 99 if assured else 0
        sub    = base + dist_f + load_f + ass_f
        gst    = round(sub * 0.05)
        total  = int(sub + gst)

        def price_row(label, value, is_total=False):
            lc = "#F1F5F9" if is_total else "#94A3B8"
            vc = "#3B82F6" if is_total else "#F1F5F9"
            fw = "700" if is_total else "400"
            fs = "0.95rem" if is_total else "0.85rem"
            top_border = "border-top:1px solid rgba(255,255,255,0.06); margin-top:6px; padding-top:12px;" if is_total else ""
            return (
                "<div style='display:flex; justify-content:space-between; align-items:center;"
                f" padding:8px 0; font-size:{fs}; font-weight:{fw}; {top_border}'>"
                f"<span style='color:{lc};'>{label}</span>"
                f"<span style='color:{vc};'>{value}</span>"
                "</div>"
            )

        table_html = (
            "<div style='background:#0D1221; border:1px solid rgba(255,255,255,0.09);"
            " border-radius:14px; padding:8px 20px 14px 20px;'>"
            + price_row("Base Fare", f"Rs.{base}")
            + price_row(f"Distance ({dist} km x Rs.{v['per_km']})", f"Rs.{dist_f}")
            + price_row("Loading / Unloading", f"Rs.{load_f}")
            + price_row("Assured Service", f"Rs.{ass_f}")
            + price_row("GST (5%)", f"Rs.{gst}")
            + price_row("Total Payable", f"Rs.{total}", is_total=True)
            + "</div>"
            + "<div style='background:rgba(16,185,129,0.07); border:1px solid rgba(16,185,129,0.2);"
            " border-radius:9px; padding:10px 16px; margin-top:10px; font-size:0.8rem;"
            " font-weight:600; color:#34D399; text-align:center;'>"
            "Lock Price - No Surprise Charges"
            "</div>"
        )
        st.markdown(table_html, unsafe_allow_html=True)

    with col2:
        signals = [
            ("lock", "No Hidden Charges",  "Fare locked at the time of booking"),
            ("bill", "Itemized Receipt",   "Full bill emailed after delivery"),
            ("undo", "Free Cancellation",  "Cancel within 10 mins - no charge"),
            ("cash", "Instant Refunds",    "Processed within 2 business days"),
        ]
        icons_map = {"lock":"🔒","bill":"📜","undo":"🔄","cash":"💸"}
        for k, title, desc in signals:
            ico = icons_map[k]
            st.markdown(
                "<div style='display:flex; align-items:flex-start; gap:14px; padding:14px 16px;"
                " margin-bottom:10px; background:#0D1221; border:1px solid rgba(255,255,255,0.07);"
                " border-radius:12px;'>"
                f"<div style='font-size:1.3rem; margin-top:2px; flex-shrink:0;'>{ico}</div>"
                "<div>"
                f"<div style='font-weight:700; font-size:0.9rem; color:#F1F5F9; margin-bottom:3px;'>{title}</div>"
                f"<div style='font-size:0.78rem; color:#64748B;'>{desc}</div>"
                "</div>"
                "</div>",
                unsafe_allow_html=True
            )
