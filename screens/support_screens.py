import streamlit as st
from utils.data import BOOKINGS, SUPPORT_TICKETS
from utils.components import section_header


# ─── Pickup & Delivery Proof ─────────────────────────────────────────────────
def render_proof():
    section_header("Pickup & Delivery Proof", "Photo confirmation at every stage — zero disputes")

    tab1, tab2 = st.tabs(["📤  Pickup Photos", "📥  Delivery Photos"])
    for tab, stage in [(tab1, "Pickup"), (tab2, "Delivery")]:
        with tab:
            c1, c2, c3 = st.columns(3)
            for col, label in zip([c1, c2, c3], ["Front View", "Side View", "Bill of Lading"]):
                with col:
                    st.markdown(
                        "<div style='background:#0D1221; border:1px dashed rgba(59,130,246,0.3);"
                        " border-radius:12px; height:130px; display:flex; flex-direction:column;"
                        " align-items:center; justify-content:center; gap:6px; margin-bottom:8px;'>"
                        "<div style='font-size:1.8rem;'>📷</div>"
                        f"<div style='font-size:0.78rem; color:#94A3B8; text-align:center;'>"
                        f"{stage}<br>{label}</div>"
                        "</div>",
                        unsafe_allow_html=True
                    )
                    st.file_uploader(
                        f"{label}", type=["jpg", "png", "jpeg"],
                        key=f"{stage}_{label}", label_visibility="collapsed"
                    )

    st.markdown("---")
    st.markdown("**📚 Trip Proof Archive**")
    for b in BOOKINGS[:3]:
        with st.container(border=True):
            left, right = st.columns([3, 1])
            with left:
                st.markdown(
                    f"<span style='font-weight:700; color:#F1F5F9;'>{b['id']}</span>"
                    f"<span style='color:#64748B; font-size:0.82rem;'>"
                    f"  ·  {b['from']} → {b['to']}  ·  {b['date']}</span>",
                    unsafe_allow_html=True
                )
            with right:
                c = "#34D399" if b["status"] == "Completed" else "#FB7185"
                st.markdown(
                    f"<p style='color:{c}; font-size:0.82rem; font-weight:600; text-align:right; margin:0;'>"
                    f"● {b['status']}</p>"
                    "<p style='color:#60A5FA; font-size:0.82rem; text-align:right; margin:0;'>📷 2 photos</p>",
                    unsafe_allow_html=True
                )


# ─── Report Issue ─────────────────────────────────────────────────────────────
def render_issue():
    section_header("Report Issue", "Raise an issue during your active trip — we respond in minutes")

    st.error("🚨  **Active Trip: BK-8904**  ·  Driver: Rajesh Kumar  ·  Koregaon Park → Viman Nagar")

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.selectbox("Issue Type", [
            "Driver requesting extra money",
            "Significant delay — no update",
            "Driver misbehavior / rude behavior",
            "Wrong vehicle sent",
            "Package handled roughly",
            "Driver not following route",
            "Other",
        ], key="ri_issue")
        st.text_area("Details", placeholder="Describe the issue in detail...", height=120, key="ri_desc")
        if st.button("Submit Report & Get Support →", key="ri_submit"):
            st.success("✅ Reported! Agent Meera S. will call you within 5 minutes.")

    with col2:
        st.markdown("**💬 Live Support**")
        with st.container(border=True):
            st.markdown(
                "<div style='min-height:180px; padding:4px 0;'>"
                "<div style='display:flex; gap:10px; margin-bottom:14px;'>"
                "<div style='font-size:1.1rem; flex-shrink:0;'>🤖</div>"
                "<div style='background:rgba(255,255,255,0.04); border-radius:0 10px 10px 10px;"
                " padding:10px 13px; font-size:0.82rem; color:#94A3B8;'>"
                "Hi! Describe your issue and I'll connect you to a live agent immediately."
                "</div></div>"
                "<div style='display:flex; gap:10px; justify-content:flex-end; margin-bottom:14px;'>"
                "<div style='background:rgba(59,130,246,0.2); border-radius:10px 0 10px 10px;"
                " padding:10px 13px; font-size:0.82rem; color:#F1F5F9;'>"
                "Driver is asking for ₹200 extra for tolls."
                "</div><div style='font-size:1.1rem; flex-shrink:0;'>👤</div></div>"
                "<div style='display:flex; gap:10px;'>"
                "<div style='font-size:1.1rem; flex-shrink:0;'>🤖</div>"
                "<div style='background:rgba(16,185,129,0.07); border:1px solid rgba(16,185,129,0.18);"
                " border-radius:0 10px 10px 10px; padding:10px 13px; font-size:0.82rem; color:#34D399;'>"
                "Tolls are already in your locked price. Do NOT pay extra. Escalating to priority support now."
                "</div></div>"
                "</div>",
                unsafe_allow_html=True
            )
        st.text_input("Type a message...", key="ri_chat", label_visibility="collapsed",
                      placeholder="Send a message to support...")


# ─── Support Ticket Timeline ─────────────────────────────────────────────────
def render_support():
    section_header("Support Ticket Timeline", "Track every ticket — accountable, transparent, resolved")

    for t in SUPPORT_TICKETS:
        with st.container(border=True):
            top_l, top_r = st.columns([3, 1])
            with top_l:
                st.markdown(
                    f"<span style='font-weight:700; color:#F1F5F9;'>{t['id']}</span>"
                    f"  <span style='color:#64748B; font-size:0.79rem;'>Opened {t['created']}</span>",
                    unsafe_allow_html=True
                )
            with top_r:
                colors = {"Open": "#FCD34D", "In Progress": "#60A5FA", "Resolved": "#34D399"}
                c = colors.get(t["status"], "#94A3B8")
                st.markdown(
                    f"<p style='color:{c}; font-weight:700; font-size:0.8rem; text-align:right; margin:0;'>"
                    f"● {t['status']}</p>",
                    unsafe_allow_html=True
                )

            st.write(t["issue"])

            i1, i2 = st.columns(2)
            i1.caption(f"👤 Agent: {t['agent']}")
            i2.caption(f"⏱ Resolution ETA: {t['eta']}")

    st.markdown("---")
    st.markdown("**Raise New Ticket**")
    c1, c2 = st.columns(2, gap="large")
    with c1:
        st.text_input("Booking ID", placeholder="e.g. BK-8821", key="st_bid")
        st.selectbox("Category", ["Billing", "Driver Behavior", "Damaged Goods", "Delay", "Other"], key="st_cat")
        st.text_area("Description", height=100, key="st_desc")
    with c2:
        st.file_uploader("Attach Proof (optional)", type=["jpg", "png", "pdf"], key="st_file")
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Submit Ticket →", key="st_submit"):
            st.success("Ticket TKT-2950 raised! We'll respond within 2 hours.")
