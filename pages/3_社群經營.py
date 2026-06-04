import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content

st.set_page_config(page_title="社群經營 | Krista", page_icon="📱", layout="wide")
apply_theme()

c = load_content()
assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

st.markdown('<p class="section-title">📱 社群經營</p>', unsafe_allow_html=True)

for work in c.get("works_social", []):
    col_img, col_text = st.columns([1, 1], gap="large")

    with col_img:
        if work.get("image"):
            img_path = os.path.join(assets_dir, work["image"])
            if os.path.exists(img_path):
                st.image(img_path, use_container_width=True)

    with col_text:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in work.get("tags", []))
        st.markdown(
            f'<div class="card">'
            f'<span class="year-badge">{work["year"]}</span>'
            f'<h3 style="color:#7A3B1E;margin:10px 0 6px 0">{work["title"]}</h3>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.markdown(work.get("description", ""))
        st.markdown(f'<div>{tags_html}</div>', unsafe_allow_html=True)

    st.divider()
