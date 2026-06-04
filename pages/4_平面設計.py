import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content

st.set_page_config(page_title="平面設計 | Krista", page_icon="🎨", layout="wide")
apply_theme()

c = load_content()
assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

st.markdown('<p class="section-title">🎨 平面設計</p>', unsafe_allow_html=True)

for i, work in enumerate(c.get("works_design", []), 1):
    st.markdown(f"### 作品 {i} ── {work['title']}")
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        if work.get("image"):
            img_path = os.path.join(assets_dir, work["image"])
            if os.path.exists(img_path):
                st.image(img_path, use_container_width=True)
        else:
            st.markdown(
                '<div class="card" style="text-align:center;padding:40px">'
                '<div style="font-size:3rem">🎨</div>'
                '<p style="color:#999">尚未上傳圖片</p>'
                '</div>',
                unsafe_allow_html=True,
            )

    with col2:
        subtitle = work.get("subtitle", "")
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in work.get("tags", []))
        st.markdown(
            f'<div class="card">'
            f'<span class="year-badge">{work["year"]}</span>'
            f'<h4 style="color:#7A3B1E;margin:10px 0 4px 0">{work["title"]}</h4>'
            f'<p style="color:#555;margin:0">{subtitle}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.markdown(work.get("description", ""))
        st.markdown(f'<div>{tags_html}</div>', unsafe_allow_html=True)

    st.divider()
