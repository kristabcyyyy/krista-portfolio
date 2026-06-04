import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content

st.set_page_config(page_title="學歷與活動 | Krista", page_icon="🎓", layout="wide")
apply_theme()

c = load_content()

st.markdown('<p class="section-title">🎓 學歷與大學活動</p>', unsafe_allow_html=True)

col_edu, col_act = st.columns(2, gap="large")

with col_edu:
    st.markdown("### 學歷")
    for edu in c.get("education", []):
        note_html = f'<p style="margin:4px 0 0 0;font-size:0.85rem;color:#888">（{edu["note"]}）</p>' if edu.get("note") else ""
        st.markdown(
            f'<div class="timeline-item">'
            f'<span class="year-badge">{edu["period"]}</span>'
            f'<h4 style="margin:8px 0 4px 0;color:#7A3B1E">{edu["school"]}</h4>'
            f'<p style="margin:0;color:#555">{edu["dept"]}</p>'
            f'{note_html}'
            f'</div>',
            unsafe_allow_html=True,
        )

with col_act:
    st.markdown("### 大學活動經歷")
    for act in c.get("activities", []):
        items_html = "".join(f"<li>{item}</li>" for item in act.get("items", []))
        st.markdown(
            f'<div class="timeline-item">'
            f'<span class="year-badge">{act["period"]}</span>'
            f'<h4 style="margin:8px 0 4px 0;color:#7A3B1E">{act["org"]}</h4>'
            f'<ul style="margin:4px 0;color:#555;padding-left:20px">{items_html}</ul>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.divider()
st.markdown("### 獎項彙整")

awards = c.get("awards", [])
if awards:
    cols = st.columns(len(awards))
    for col, award in zip(cols, awards):
        with col:
            st.markdown(
                f'<div class="card" style="text-align:center">'
                f'<div style="font-size:2.5rem">{award["icon"]}</div>'
                f'<div style="font-weight:700;color:#7A3B1E;margin:8px 0 4px 0">{award["title"]}</div>'
                f'<div style="font-size:0.85rem;color:#888">{award["subtitle"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
