import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content

st.set_page_config(page_title="工作經歷 | Krista", page_icon="💼", layout="wide")
apply_theme()

c = load_content()

st.markdown('<p class="section-title">💼 工作經歷</p>', unsafe_allow_html=True)
st.markdown("### 兼職經歷")

for job in c.get("experience", []):
    tags_html = "".join(f'<span class="tag-outline">{t}</span>' for t in job.get("tags", []))
    st.markdown(
        f'<div class="timeline-item">'
        f'<span class="year-badge">{job["period"]}</span>'
        f'<h4 style="margin:8px 0 2px 0;color:#7A3B1E">{job["company"]} ── {job["title"]}</h4>'
        f'<p style="color:#555;margin:0 0 8px 0">{job["desc"]}</p>'
        f'{tags_html}'
        f'</div>',
        unsafe_allow_html=True,
    )

st.divider()
st.markdown("### 聯絡我")
c1, c2 = st.columns(2)
with c1:
    ig = c.get("instagram", "")
    handle = ig.rstrip("/").split("/")[-1] if ig else "krista_cyy"
    st.link_button(f"📸 Instagram @{handle}", ig or "#", use_container_width=True)
with c2:
    st.link_button(f"📧 {c.get('email','')}", f"mailto:{c.get('email','')}", use_container_width=True)
