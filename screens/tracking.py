import streamlit as st
import streamlit.components.v1 as components
from utils.components import section_header, milestone_html, folium_map_html

# Pune coordinates for demo
PICKUP_LAT, PICKUP_LNG  = 18.5362, 73.8946   # Koregaon Park
DROP_LAT,   DROP_LNG    = 18.5679, 73.9143   # Viman Nagar
DRIVER_LAT, DRIVER_LNG  = 18.5480, 73.9010   # En route

def render():
    section_header("Live Tracking", "Real-time driver location and dynamic ETA updates")

    col_map, col_info = st.columns([1.6, 1], gap="large")

    with col_map:
        map_html = folium_map_html(
            center_lat=18.5500, center_lng=73.9050, zoom=13,
            markers=[
                {"lat": PICKUP_LAT, "lng": PICKUP_LNG,  "popup": "📍 Pickup: Koregaon Park", "color": "green"},
                {"lat": DRIVER_LAT, "lng": DRIVER_LNG,  "popup": "🚚 Driver: Rajesh Kumar",   "color": "blue"},
                {"lat": DROP_LAT,   "lng": DROP_LNG,    "popup": "🏁 Drop: Viman Nagar",      "color": "red"},
            ]
        )
        components.html(map_html, height=395, scrolling=False)

        # ETA banner below map
        st.markdown("""
        <div style='display:flex; gap:10px; margin-top:10px;'>
            <div style='flex:1; background:#0D1221; border:1px solid rgba(59,130,246,0.2);
                        border-radius:10px; padding:12px 16px; text-align:center;'>
                <div style='font-size:0.72rem; color:#64748B; text-transform:uppercase;
                            letter-spacing:0.05em; margin-bottom:4px;'>ETA</div>
                <div style='font-family:"Bricolage Grotesque",sans-serif; font-size:1.3rem;
                            font-weight:800; color:#60A5FA;'>12 min</div>
            </div>
            <div style='flex:1; background:#0D1221; border:1px solid rgba(16,185,129,0.2);
                        border-radius:10px; padding:12px 16px; text-align:center;'>
                <div style='font-size:0.72rem; color:#64748B; text-transform:uppercase;
                            letter-spacing:0.05em; margin-bottom:4px;'>Distance Left</div>
                <div style='font-family:"Bricolage Grotesque",sans-serif; font-size:1.3rem;
                            font-weight:800; color:#34D399;'>3.2 km</div>
            </div>
            <div style='flex:1; background:#0D1221; border:1px solid rgba(245,158,11,0.2);
                        border-radius:10px; padding:12px 16px; text-align:center;'>
                <div style='font-size:0.72rem; color:#64748B; text-transform:uppercase;
                            letter-spacing:0.05em; margin-bottom:4px;'>Driver Speed</div>
                <div style='font-family:"Bricolage Grotesque",sans-serif; font-size:1.3rem;
                            font-weight:800; color:#FCD34D;'>28 km/h</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_info:
        # Driver pill
        st.markdown("""
        <div style='background:#0D1221; border:1px solid rgba(255,255,255,0.08);
                    border-radius:12px; padding:14px 16px; margin-bottom:14px;
                    display:flex; align-items:center; gap:12px;'>
            <div style='font-size:2rem;'>👨‍✈️</div>
            <div>
                <div style='font-weight:700; font-size:0.95rem; color:#F1F5F9;'>Rajesh Kumar</div>
                <div style='font-size:0.78rem; color:#64748B; margin-top:2px;'>
                    Tata Ace &nbsp;·&nbsp; MH-12 AB-4521 &nbsp;·&nbsp; ⭐ 4.9
                </div>
            </div>
            <div style='margin-left:auto;'>
                <div style='background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.2);
                            border-radius:20px; padding:4px 10px; font-size:0.72rem;
                            font-weight:700; color:#34D399;'>● EN ROUTE</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='font-weight:700; font-size:0.85rem; color:#F1F5F9; margin-bottom:10px;'>Trip Milestones</div>", unsafe_allow_html=True)

        milestones = [
            ("✓", "Driver Assigned",       "10:02 AM", True,  False),
            ("✓", "Driver En Route",        "10:15 AM", True,  False),
            ("✓", "Reached Pickup Point",   "10:28 AM", True,  False),
            ("→", "Goods Loaded",           "In Progress", False, True),
            ("○", "In Transit",             "Upcoming", False, False),
            ("○", "Delivery Completed",     "Upcoming", False, False),
        ]
        for icon, label, t, done, active in milestones:
            st.markdown(milestone_html(icon, label, t, done, active), unsafe_allow_html=True)

        st.markdown("""
        <div style='margin-top:12px; background:rgba(59,130,246,0.07);
                    border:1px solid rgba(59,130,246,0.18); border-radius:10px;
                    padding:11px 14px; font-size:0.82rem; color:#60A5FA; font-weight:500;'>
            🔔 &nbsp;Driver is 5 minutes from your location
        </div>
        """, unsafe_allow_html=True)
