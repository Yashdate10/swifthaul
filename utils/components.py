import streamlit as st

def section_header(title: str, subtitle: str = ""):
    st.markdown(f"<div class='sh-title'>{title}</div>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<div class='sh-sub'>{subtitle}</div>", unsafe_allow_html=True)

def badge(text: str, style: str = "b-blue") -> str:
    """Returns HTML for a badge. style: b-blue | b-emerald | b-amber | b-rose | b-violet"""
    return f"<span class='sh-badge {style}'>{text}</span>"

def stat_card(value: str, label: str, sub: str = "", sub_color: str = "#10B981"):
    st.markdown(f"""
    <div class='stat-strip'>
        <div class='sv'>{value}</div>
        <div class='sl'>{label}</div>
        {"<div class='ss' style='color:" + sub_color + ";'>" + sub + "</div>" if sub else ""}
    </div>
    """, unsafe_allow_html=True)

def driver_card_html(d: dict) -> str:
    """Renders a clean driver card. No raw HTML tags exposed."""
    if d["badge"] == "Top Performer":
        bdg = badge("🏅 Top Performer", "b-amber")
    elif d["badge"] == "Verified":
        bdg = badge("✔ Verified", "b-emerald")
    else:
        bdg = ""

    rating = d["rating"]
    if rating >= 4.5:
        r_color = "#34D399"
    elif rating >= 4.0:
        r_color = "#FCD34D"
    else:
        r_color = "#FB7185"

    complaint_color = "#34D399" if d["complaint_rate"] < 2 else "#FCD34D" if d["complaint_rate"] < 3.5 else "#FB7185"

    return f"""
    <div class='sh-card' style='display:flex; align-items:center; gap:16px;'>
        <div class='driver-avatar'>{d['photo']}</div>
        <div style='flex:1; min-width:0;'>
            <div style='display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:4px;'>
                <span class='driver-name'>{d['name']}</span>
                {bdg}
            </div>
            <div class='driver-meta'>{d['vehicle']} &nbsp;·&nbsp; {d['exp']} experience &nbsp;·&nbsp; ID: {d['id']}</div>
            <div style='display:flex; gap:20px; margin-top:12px;'>
                <div style='text-align:center;'>
                    <div class='rating-num' style='color:{r_color};'>{rating} ★</div>
                    <div class='rating-label'>Rating</div>
                </div>
                <div style='width:1px; background:rgba(255,255,255,0.06);'></div>
                <div style='text-align:center;'>
                    <div class='rating-num' style='color:#60A5FA;'>{d['trips']:,}</div>
                    <div class='rating-label'>Trips</div>
                </div>
                <div style='width:1px; background:rgba(255,255,255,0.06);'></div>
                <div style='text-align:center;'>
                    <div class='rating-num' style='color:{complaint_color};'>{d['complaint_rate']}%</div>
                    <div class='rating-label'>Complaint Rate</div>
                </div>
            </div>
        </div>
    </div>
    """

def price_table(rows: list, locked: bool = True) -> str:
    """rows = list of (label, value, is_total)"""
    rows_html = ""
    for label, value, is_total in rows:
        cls = "price-row total" if is_total else "price-row"
        rows_html += f"<div class='{cls}'><span class='pl'>{label}</span><span class='pr'>{value}</span></div>"
    lock = "<div class='locked-badge'>🔒 Price Locked — No Surprise Charges</div>" if locked else ""
    return f"<div class='price-table'>{rows_html}</div>{lock}"

def milestone_html(icon_char: str, label: str, time_str: str, done: bool, active: bool = False) -> str:
    if done:
        bg = "rgba(16,185,129,0.15)"; border = "rgba(16,185,129,0.3)"; lc = "#34D399"
    elif active:
        bg = "rgba(59,130,246,0.15)"; border = "rgba(59,130,246,0.3)"; lc = "#60A5FA"
    else:
        bg = "rgba(255,255,255,0.03)"; border = "rgba(255,255,255,0.08)"; lc = "#64748B"

    return f"""
    <div class='milestone'>
        <div class='ms-icon' style='background:{bg}; border:1px solid {border};'>{icon_char}</div>
        <div>
            <div class='ms-label' style='color:{"#F1F5F9" if (done or active) else "#64748B"};'>{label}</div>
            <div class='ms-time'>{time_str}</div>
        </div>
    </div>
    """

def folium_map_html(center_lat: float, center_lng: float, markers: list = None, zoom: int = 13) -> str:
    """
    Returns an HTML string with an embedded Folium/Leaflet map.
    markers: list of dicts with keys: lat, lng, popup, color (optional)
    """
    import json
    markers = markers or []
    markers_js = json.dumps(markers)

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <style>
            * {{ margin:0; padding:0; box-sizing:border-box; }}
            body {{ background:#070B14; }}
            #map {{ width:100%; height:380px; border-radius:14px; overflow:hidden; }}
        </style>
    </head>
    <body>
        <div id="map"></div>
        <script>
            var map = L.map('map', {{
                center: [{center_lat}, {center_lng}],
                zoom: {zoom},
                zoomControl: true,
                attributionControl: false
            }});

            L.tileLayer('https://{{s}}.basemaps.cartocdn.com/dark_all/{{z}}/{{x}}/{{y}}{{r}}.png', {{
                attribution: '&copy; OpenStreetMap &copy; CartoDB',
                subdomains: 'abcd',
                maxZoom: 19
            }}).addTo(map);

            var markers = {markers_js};
            var colors = {{ 'blue':'#3B82F6','green':'#10B981','red':'#F43F5E','amber':'#F59E0B','cyan':'#06B6D4' }};

            markers.forEach(function(m) {{
                var color = colors[m.color] || '#3B82F6';
                var svgIcon = L.divIcon({{
                    html: '<div style="width:16px;height:16px;border-radius:50%;background:' + color + ';border:3px solid rgba(255,255,255,0.8);box-shadow:0 0 12px ' + color + '88;"></div>',
                    className: '',
                    iconSize: [16,16],
                    iconAnchor: [8,8],
                    popupAnchor: [0,-12]
                }});
                L.marker([m.lat, m.lng], {{icon: svgIcon}})
                  .addTo(map)
                  .bindPopup('<div style="font-family:sans-serif;font-size:13px;color:#111;padding:4px 6px;">' + m.popup + '</div>');
            }});

            // Draw route line if 2+ markers
            if (markers.length >= 2) {{
                var latlngs = markers.map(function(m) {{ return [m.lat, m.lng]; }});
                L.polyline(latlngs, {{
                    color: '#3B82F6',
                    weight: 3,
                    opacity: 0.7,
                    dashArray: '8,6'
                }}).addTo(map);
            }}
        </script>
    </body>
    </html>
    """
