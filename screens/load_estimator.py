import streamlit as st
from utils.data import ITEMS, VEHICLES
from utils.components import section_header

def render():
    section_header("Smart Load Estimator", "Select items and get an instant vehicle recommendation")

    col1, col2 = st.columns([1, 1], gap="large")
    item_counts = {}

    with col1:
        st.markdown("<div style='font-weight:600; font-size:0.85rem; color:#94A3B8; margin-bottom:12px; text-transform:uppercase; letter-spacing:0.05em;'>Select Items</div>", unsafe_allow_html=True)
        for item, wt in ITEMS.items():
            item_counts[item] = st.number_input(f"{item}  (≈ {wt} kg each)", 0, 20, 0, key=f"le_{item}")

    total_weight = sum(item_counts[i] * ITEMS[i] for i in item_counts)

    if total_weight <= 20:      rec_veh = "Two Wheeler"
    elif total_weight <= 500:   rec_veh = "Small Truck"
    elif total_weight <= 1500:  rec_veh = "Medium Truck"
    else:                       rec_veh = "Large Truck"

    v = VEHICLES[rec_veh]

    with col2:
        weight_pct = min(100, int(total_weight / 4000 * 100))
        bar_color  = "#34D399" if weight_pct < 60 else "#FCD34D" if weight_pct < 85 else "#FB7185"

        st.markdown(f"""
        <div style='background:#0D1221; border:1px solid rgba(255,255,255,0.08);
                    border-radius:16px; padding:24px;'>
            <div style='font-size:0.75rem; color:#64748B; text-transform:uppercase;
                        letter-spacing:0.06em; margin-bottom:6px;'>Total Estimated Load</div>
            <div style='font-family:"Bricolage Grotesque",sans-serif; font-size:2.8rem;
                        font-weight:800; color:#F1F5F9; margin-bottom:4px;'>{total_weight} kg</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:4px; height:6px; margin-bottom:18px;'>
                <div style='height:6px; border-radius:4px; width:{weight_pct}%;
                            background:{bar_color}; transition:width 0.3s;'></div>
            </div>
            <div style='font-size:0.75rem; color:#64748B; text-transform:uppercase;
                        letter-spacing:0.06em; margin-bottom:8px;'>Recommended Vehicle</div>
            <div style='display:flex; align-items:center; gap:12px; margin-bottom:16px;'>
                <div style='font-size:2rem;'>{v['icon']}</div>
                <div>
                    <div style='font-family:"Bricolage Grotesque",sans-serif; font-size:1.1rem;
                                font-weight:700; color:#F1F5F9;'>{rec_veh}</div>
                    <div style='font-size:0.78rem; color:#64748B;'>Capacity: {v['capacity']}</div>
                </div>
            </div>
            <div style='background:rgba(245,158,11,0.07); border:1px solid rgba(245,158,11,0.18);
                        border-radius:8px; padding:10px 14px; font-size:0.82rem;
                        font-weight:600; color:#FCD34D; text-align:center;'>
                ⚡ Est. Fare: ₹{v['base'] + 50}–₹{v['base'] + total_weight // 8 * 5 + 100}
            </div>
        </div>
        """, unsafe_allow_html=True)

        if total_weight == 0:
            st.info("Select items on the left to get a recommendation.")
        elif total_weight > 4000:
            st.warning("Load exceeds a single truck. Consider splitting into 2 trips.")
