import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

st.set_page_config(
    page_title="SwiftHaul — Smart Logistics",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded",
)

from utils.styles import load_css
st.markdown(load_css(), unsafe_allow_html=True)

st.markdown("""
<style>
/* ── Sidebar nav overrides ── */
[data-testid="stSidebar"] { padding-top: 0 !important; }
[data-testid="stSidebar"] .stRadio [data-testid="stWidgetLabel"] { display: none; }
[data-testid="stSidebar"] .stRadio > div { gap: 1px !important; }
[data-testid="stSidebar"] .stRadio label {
    display: flex !important;
    align-items: center !important;
    padding: 9px 14px !important;
    border-radius: 10px !important;
    font-size: 0.83rem !important;
    font-weight: 500 !important;
    color: #64748B !important;
    transition: all 0.15s !important;
    margin: 1px 4px !important;
    cursor: pointer !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    color: #F1F5F9 !important;
    background: rgba(255,255,255,0.05) !important;
}
/* Active nav item */
[data-testid="stSidebar"] .stRadio [data-baseweb="radio"] input:checked + div ~ div label,
[data-testid="stSidebar"] .stRadio label[data-checked="true"] {
    color: #F1F5F9 !important;
    background: rgba(59,130,246,0.12) !important;
    font-weight: 600 !important;
}
/* Nav group separator */
.nav-sep {
    font-size: 0.64rem; font-weight: 700; color: #1E293B;
    text-transform: uppercase; letter-spacing: 0.1em;
    padding: 10px 18px 3px 18px; margin-top: 2px;
}
/* Metric card */
[data-testid="stMetric"] {
    background: #0D1221 !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
    padding: 16px 18px !important;
}
[data-testid="stMetricValue"] {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    color: #F1F5F9 !important;
    font-size: 1.5rem !important;
}
[data-testid="stMetricLabel"]  { color: #64748B !important; font-size: 0.76rem !important; }
[data-testid="stMetricDelta"]  { font-size: 0.74rem !important; }
/* Native container border */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: rgba(255,255,255,0.09) !important;
    border-radius: 14px !important;
    background: #0D1221 !important;
    padding: 16px 18px !important;
}
/* Tabs */
div.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    border-bottom: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 0 !important;
    padding: 0 !important;
    gap: 0 !important;
}
div.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border-radius: 0 !important;
    color: #64748B !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    padding: 10px 20px !important;
    border-bottom: 2px solid transparent !important;
}
div.stTabs [aria-selected="true"] {
    background: transparent !important;
    color: #F1F5F9 !important;
    border-bottom: 2px solid #3B82F6 !important;
}
/* Caption */
.stCaption, [data-testid="stCaptionContainer"] { color: #64748B !important; }
/* Divider */
[data-testid="stDivider"], hr { border-color: rgba(255,255,255,0.06) !important; }
/* Hide radio circle dots in sidebar */
[data-testid="stSidebar"] .stRadio > div > label > div:first-child { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ── Screen imports ────────────────────────────────────────────────────────────
from screens.home            import render             as home
from screens.drivers         import render             as drivers
from screens.price_lock      import render             as price_lock
from screens.load_estimator  import render             as load_estimator
from screens.tracking        import render             as tracking
from screens.support_screens import (
    render_proof   as proof,
    render_issue   as issue,
    render_support as support,
)
from screens.booking_screens import (
    render_insurance  as insurance,
    render_top_rated  as top_rated,
    render_timeslot   as timeslot,
    render_repeat     as repeat,
)
from screens.misc_screens import (
    render_dashboard     as dashboard,
    render_membership    as membership,
    render_multistop     as multistop,
    render_notifications as notifications,
    render_vendors       as vendors,
    render_dispute       as dispute,
)

# ── Screen registry ───────────────────────────────────────────────────────────
# format: label → (screen_id, group)
SCREENS = {
    "🏠  Home":                    ("home",           "MAIN"),
    "👤  Driver Transparency":     ("drivers",        "BOOKING"),
    "💰  Price Lock":              ("price_lock",     "BOOKING"),
    "📦  Load Estimator":          ("load_estimator", "BOOKING"),
    "📍  Live Tracking":           ("tracking",       "BOOKING"),
    "🛡️  Insurance Add-On":        ("insurance",      "BOOKING"),
    "⏱️  Time Slot Booking":       ("timeslot",       "BOOKING"),
    "🔁  Repeat / Saved Jobs":     ("repeat",         "BOOKING"),
    "📸  Proof of Delivery":       ("proof",          "TRIP"),
    "⚠️  Report Issue":            ("issue",          "TRIP"),
    "🏆  Top Rated Filter":        ("top_rated",      "TRIP"),
    "📊  Business Dashboard":      ("dashboard",      "INSIGHTS"),
    "🎯  Membership Plans":        ("membership",     "INSIGHTS"),
    "🚏  Multi-Stop Planner":      ("multistop",      "INSIGHTS"),
    "🔔  Notifications":           ("notifications",  "INSIGHTS"),
    "🏢  Vendor Marketplace":      ("vendors",        "MORE"),
    "🎫  Support Timeline":        ("support",        "MORE"),
    "🚨  Dispute Resolution":      ("dispute",        "MORE"),
}

# Must match SCREENS order exactly
FN_LIST = [
    home, drivers, price_lock, load_estimator, tracking,
    insurance, timeslot, repeat,
    proof, issue, top_rated,
    dashboard, membership, multistop, notifications,
    vendors, support, dispute,
]
DISPATCH = {v[0]: fn for (v, fn) in zip(SCREENS.values(), FN_LIST)}

GROUP_LABELS = {
    "MAIN":     None,
    "BOOKING":  "Booking",
    "TRIP":     "Active Trip",
    "INSIGHTS": "Insights",
    "MORE":     "More",
}

# ── Sidebar ───────────────────────────────────────────────────────────────────
all_labels = list(SCREENS.keys())

# Handle navigation triggered by home screen cards BEFORE the widget renders
if "nav_target" in st.session_state:
    target = st.session_state.pop("nav_target")
    if target in all_labels:
        st.session_state["nav_radio"] = target

with st.sidebar:
    # Logo block
    st.markdown(
        "<div style='padding:20px 16px 16px 16px; border-bottom:1px solid rgba(255,255,255,0.06);'>"
        "<div style='display:flex; align-items:center; gap:10px;'>"
        "<div style='width:38px; height:38px; "
        "background:linear-gradient(135deg,#3B82F6 0%,#8B5CF6 100%);"
        "border-radius:10px; display:flex; align-items:center;"
        "justify-content:center; font-size:1.1rem; flex-shrink:0;'>🚚</div>"
        "<div>"
        "<div style='font-family:\"Bricolage Grotesque\",sans-serif; font-size:1.15rem;"
        "font-weight:800; color:#F1F5F9; letter-spacing:-0.01em;'>SwiftHaul</div>"
        "<div style='font-size:0.63rem; color:#3B82F6; font-weight:700;"
        "letter-spacing:0.12em; text-transform:uppercase; margin-top:1px;'>Smart Logistics</div>"
        "</div></div></div>",
        unsafe_allow_html=True
    )

    # Build grouped nav separators (decorative — rendered above radio)
    prev_group = None
    for label in all_labels:
        group = SCREENS[label][1]
        if group != prev_group and GROUP_LABELS[group]:
            st.markdown(
                "<div class='nav-sep'>" + GROUP_LABELS[group] + "</div>",
                unsafe_allow_html=True
            )
        prev_group = group

    # The actual radio (Streamlit renders it all at once — group labels above are decorative)
    selected_label = st.radio(
        "nav", all_labels,
        label_visibility="collapsed",
        key="nav_radio"
    )

    st.markdown(
        "<div style='margin-top:20px; padding:0 14px 16px 14px;"
        "border-top:1px solid rgba(255,255,255,0.05); padding-top:14px;'>"
        "<div style='font-size:0.7rem; color:#1E293B;'>Capstone Project Demo</div>"
        "<div style='font-size:0.7rem; color:#3B82F6; margin-top:2px;'>SwiftHaul v1.0 · Concept UI</div>"
        "</div>",
        unsafe_allow_html=True
    )

# ── Render selected screen ────────────────────────────────────────────────────
screen_id = SCREENS[selected_label][0]
DISPATCH[screen_id]()