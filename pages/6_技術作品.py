import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content

st.set_page_config(page_title="技術作品 | Krista", page_icon="🛠️", layout="wide")
apply_theme()

c = load_content()

st.markdown('<p class="section-title">🛠️ 技術作品</p>', unsafe_allow_html=True)
st.info("📌 這是我轉往技術方向後的學習成果，持續更新中！", icon="🚀")

for i, proj in enumerate(c.get("tech_projects", []), 1):
    st.markdown(f"### 作品 {i} ── {proj['title']}")
    col1, col2 = st.columns([1.5, 1], gap="large")

    with col1:
        st.markdown(
            f'<div class="card">'
            f'<span class="year-badge">{proj["year"]}</span>'
            f'<h4 style="color:#7A3B1E;margin:10px 0 8px 0">{proj["title"]}</h4>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.markdown(proj.get("description", ""))
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in proj.get("tags", []))
        st.markdown(f'<div style="margin-top:8px">{tags_html}</div>', unsafe_allow_html=True)

    with col2:
        pipeline = proj.get("pipeline", [])
        if pipeline:
            steps = "".join(f'<div style="line-height:2;color:#555">{i+1}️⃣ {step}<br></div>' for i, step in enumerate(pipeline))
            st.markdown(
                f'<div class="card" style="text-align:center">'
                f'<h4 style="color:#7A3B1E">系統架構</h4>'
                f'<div style="text-align:left;font-size:0.9rem">{steps}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    st.divider()

st.markdown("### 目前正在學習 🌱")
learning = c.get("learning", [])
c1, c2 = st.columns(2)
for i, item in enumerate(learning):
    col = c1 if i % 2 == 0 else c2
    with col:
        st.markdown(
            f'<div class="card">'
            f'<p style="font-size:1.1rem;font-weight:700;margin:0 0 6px 0;color:#7A3B1E">{item["icon"]} {item["title"]}</p>'
            f'<p style="color:#666;font-size:0.9rem;margin:0">{item["desc"]}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )
