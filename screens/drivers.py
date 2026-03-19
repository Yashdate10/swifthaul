import streamlit as st
from utils.data import DRIVERS
from utils.components import section_header, driver_card_html

def render():
    section_header("Driver Transparency", "Complete driver profiles before you confirm a booking")

    col_f, col_s = st.columns([1, 2.5])
    with col_f:
        min_r = st.slider("Min Rating", 3.0, 5.0, 4.0, 0.1, key="dt_slider")
        top_only = st.toggle("Top Rated Only", key="dt_top")

    filtered = [d for d in DRIVERS if d["rating"] >= min_r]
    if top_only:
        filtered = [d for d in filtered if d["badge"] == "Top Performer"]

    st.markdown(f"""
    <div style='font-size:0.82rem; color:#64748B; margin-bottom:16px;'>
        Showing <strong style='color:#60A5FA;'>{len(filtered)}</strong> of {len(DRIVERS)} drivers
    </div>
    """, unsafe_allow_html=True)

    for d in filtered:
        col_card, col_btn = st.columns([5, 1])
        with col_card:
            st.markdown(driver_card_html(d), unsafe_allow_html=True)
        with col_btn:
            st.markdown("<div style='margin-top:30px;'></div>", unsafe_allow_html=True)
            if st.button(f"Book", key=f"dt_book_{d['id']}"):
                st.success(f"✅ Booking confirmed with {d['name']}!")

    if not filtered:
        st.info("No drivers match the selected filters. Try adjusting the rating slider.")
