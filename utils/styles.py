def load_css():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Bricolage+Grotesque:wght@400;600;700;800&display=swap');

/* Helper heading classes — avoids escaping font-family in Python f-strings */
.hd     { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; color: #F1F5F9; }
.hd-sm  { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 0.88rem; color: #F1F5F9; }
.hd-md  { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 1.05rem; color: #F1F5F9; }
.hd-lg  { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 1.35rem; color: #F1F5F9; }
.hd-xl  { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 2rem;    color: #F1F5F9; }
.hd-2xl { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 2.2rem;  color: #F1F5F9; }
.clr-blue   { color: #3B82F6 !important; }
.clr-green  { color: #34D399 !important; }
.clr-amber  { color: #FCD34D !important; }
.clr-muted  { color: #64748B !important; }
.clr-muted2 { color: #94A3B8 !important; }

:root {
    --bg:        #070B14;
    --surface:   #0D1221;
    --surface2:  #111827;
    --border:    rgba(255,255,255,0.06);
    --border2:   rgba(255,255,255,0.10);
    --blue:      #3B82F6;
    --blue-dark: #1D4ED8;
    --cyan:      #06B6D4;
    --emerald:   #10B981;
    --amber:     #F59E0B;
    --rose:      #F43F5E;
    --violet:    #8B5CF6;
    --text:      #F1F5F9;
    --muted:     #64748B;
    --muted2:    #94A3B8;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

h1,h2,h3,h4,h5 {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    color: var(--text) !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border2) !important;
    padding-top: 0 !important;
}
[data-testid="stSidebar"] > div:first-child { padding-top: 0 !important; }
[data-testid="stSidebar"] .stRadio > div { gap: 2px !important; }
[data-testid="stSidebar"] .stRadio label {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.82rem !important;
    color: var(--muted2) !important;
    padding: 8px 12px !important;
    border-radius: 8px !important;
    transition: all 0.15s !important;
    cursor: pointer !important;
    display: block !important;
    width: 100% !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    color: var(--text) !important;
    background: rgba(255,255,255,0.04) !important;
}

/* ── Buttons ── */
.stButton > button {
    background: var(--blue) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    padding: 10px 20px !important;
    width: 100% !important;
    transition: all 0.2s !important;
    letter-spacing: 0.01em !important;
}
.stButton > button:hover {
    background: var(--blue-dark) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(59,130,246,0.35) !important;
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stTextArea > div > div > textarea,
.stNumberInput > div > div > input {
    background: var(--surface2) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.88rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--blue) !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.15) !important;
}
.stSelectbox label, .stTextInput label, .stTextArea label,
.stSlider label, .stNumberInput label, .stRadio > label,
.stDateInput label, .stMultiSelect label, .stCheckbox label,
.stToggle label {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    color: var(--muted2) !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
    margin-bottom: 4px !important;
}

/* ── Tabs ── */
div.stTabs [data-baseweb="tab-list"] {
    background: var(--surface) !important;
    border-radius: 10px !important;
    padding: 4px !important;
    gap: 2px !important;
    border: 1px solid var(--border2) !important;
}
div.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border-radius: 7px !important;
    color: var(--muted2) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.83rem !important;
    padding: 8px 18px !important;
    border: none !important;
}
div.stTabs [aria-selected="true"] {
    background: var(--blue) !important;
    color: #fff !important;
}

/* ── Metrics ── */
[data-testid="stMetric"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 18px 20px !important;
}
[data-testid="stMetricLabel"] { color: var(--muted2) !important; font-size: 0.78rem !important; }
[data-testid="stMetricValue"] { color: var(--text) !important; font-family: 'Bricolage Grotesque', sans-serif !important; }

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 24px 0 !important; }

/* ── Alert / Success ── */
[data-testid="stAlert"] {
    border-radius: 10px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.88rem !important;
}

/* ── Toggle / Checkbox ── */
[data-testid="stCheckbox"] span,
[data-testid="stToggle"] span { color: var(--text) !important; }

/* ── Multiselect ── */
[data-testid="stMultiSelect"] > div {
    background: var(--surface2) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 8px !important;
}

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    background: var(--surface2) !important;
    border: 1px dashed var(--border2) !important;
    border-radius: 10px !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 4px; }

/* ── Section headings ── */
.sh-title {
    font-family: 'Bricolage Grotesque', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #F1F5F9;
    margin-bottom: 2px;
}
.sh-sub {
    font-size: 0.84rem;
    color: var(--muted2);
    margin-bottom: 24px;
}

/* ── Card ── */
.sh-card {
    background: var(--surface2);
    border: 1px solid var(--border2);
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 12px;
    transition: border-color 0.2s;
}
.sh-card:hover { border-color: rgba(59,130,246,0.35); }

/* ── Badge ── */
.sh-badge {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.71rem;
    font-weight: 700;
    letter-spacing: 0.03em;
}
.b-blue    { background: rgba(59,130,246,.15);  color: #60A5FA; border: 1px solid rgba(59,130,246,.25); }
.b-emerald { background: rgba(16,185,129,.12);  color: #34D399; border: 1px solid rgba(16,185,129,.25); }
.b-amber   { background: rgba(245,158,11,.12);  color: #FCD34D; border: 1px solid rgba(245,158,11,.25); }
.b-rose    { background: rgba(244,63,94,.12);   color: #FB7185; border: 1px solid rgba(244,63,94,.25); }
.b-violet  { background: rgba(139,92,246,.12);  color: #A78BFA; border: 1px solid rgba(139,92,246,.25); }

/* ── Stat strip ── */
.stat-strip {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px 22px;
    text-align: center;
}
.stat-strip .sv {
    font-family: 'Bricolage Grotesque', sans-serif;
    font-size: 1.7rem;
    font-weight: 800;
    color: #F1F5F9;
}
.stat-strip .sl { font-size: 0.75rem; color: var(--muted2); text-transform: uppercase; letter-spacing: 0.07em; margin-top: 2px; }
.stat-strip .ss { font-size: 0.78rem; margin-top: 4px; }

/* ── Price table ── */
.price-table {
    background: var(--surface2);
    border: 1px solid var(--border2);
    border-radius: 14px;
    overflow: hidden;
}
.price-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 20px;
    border-bottom: 1px solid var(--border);
    font-size: 0.88rem;
}
.price-row:last-child { border-bottom: none; font-weight: 700; font-size: 0.96rem; }
.price-row .pl { color: var(--muted2); }
.price-row .pr { color: var(--text); }
.price-row.total .pr { color: var(--blue); font-size: 1.1rem; }

.locked-badge {
    background: rgba(16,185,129,0.08);
    border: 1px solid rgba(16,185,129,0.2);
    color: #34D399;
    border-radius: 8px;
    padding: 10px 16px;
    font-size: 0.82rem;
    font-weight: 600;
    text-align: center;
    margin-top: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
}

/* ── Plan card ── */
.plan-card {
    background: var(--surface2);
    border: 1px solid var(--border2);
    border-radius: 16px;
    padding: 24px 20px;
    height: 100%;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s, transform 0.2s;
}
.plan-card:hover { border-color: rgba(59,130,246,.4); transform: translateY(-2px); }
.plan-card.featured { border-color: var(--blue); }
.plan-card .plan-name { font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.1rem; font-weight: 700; margin-bottom: 4px; }
.plan-card .plan-price { font-family: 'Bricolage Grotesque', sans-serif; font-size: 2rem; font-weight: 800; color: #fff; margin: 10px 0 4px 0; }
.plan-card .plan-sub { font-size: 0.78rem; color: var(--muted2); margin-bottom: 16px; }
.plan-card .plan-feat { font-size: 0.82rem; color: var(--muted2); padding: 5px 0; display: flex; align-items: center; gap: 8px; }
.plan-card .plan-feat span { color: var(--emerald); }

/* ── Timeline ── */
.tl-item { display: flex; gap: 14px; margin-bottom: 0; }
.tl-dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; margin-top: 5px; }
.tl-line-wrap { display: flex; flex-direction: column; align-items: center; width: 10px; flex-shrink: 0; }
.tl-connector { width: 2px; background: var(--border2); flex: 1; min-height: 20px; margin-top: 4px; }

/* ── Notification ── */
.notif-item {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 14px 16px;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 8px;
    transition: border-color 0.15s;
}
.notif-item:hover { border-color: var(--border2); }
.notif-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; margin-top: 5px; }

/* ── Milestone ── */
.milestone { display: flex; align-items: center; gap: 12px; padding: 10px 0; }
.ms-icon { width: 34px; height: 34px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 0.85rem; flex-shrink: 0; }
.ms-label { font-size: 0.88rem; font-weight: 600; }
.ms-time { font-size: 0.75rem; color: var(--muted); }

/* ── Driver profile ── */
.driver-avatar { width: 52px; height: 52px; border-radius: 50%; background: var(--surface); border: 2px solid var(--border2); display: flex; align-items: center; justify-content: center; font-size: 1.5rem; flex-shrink: 0; }
.driver-name { font-family: 'Bricolage Grotesque', sans-serif; font-size: 1rem; font-weight: 700; color: var(--text); }
.driver-meta { font-size: 0.78rem; color: var(--muted2); margin-top: 2px; }
.rating-num { font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.15rem; font-weight: 800; }
.rating-label { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; margin-top: 1px; }
</style>
"""
