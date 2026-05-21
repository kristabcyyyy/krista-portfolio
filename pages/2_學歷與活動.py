import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="學歷與活動 | Krista", page_icon="🎓", layout="wide")
apply_theme()

st.markdown('<p class="section-title">🎓 學歷與大學活動</p>', unsafe_allow_html=True)

col_edu, col_act = st.columns(2, gap="large")

# ── 學歷 ──────────────────────────────────────────────────────────────────────
with col_edu:
    st.markdown("### 學歷")

    st.markdown(
        '<div class="timeline-item">'
        '<span class="year-badge">2021 – 至今</span>'
        '<h4 style="margin:8px 0 4px 0;color:#7A3B1E">輔仁大學</h4>'
        '<p style="margin:0;color:#555">統計資訊學系</p>'
        '<p style="margin:4px 0 0 0;font-size:0.85rem;color:#888">（大一時為數學系資訊數學組，後轉系）</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="timeline-item">'
        '<span class="year-badge">2018 – 2021</span>'
        '<h4 style="margin:8px 0 4px 0;color:#7A3B1E">台中女中</h4>'
        '<p style="margin:0;color:#555">普通科</p>'
        '</div>',
        unsafe_allow_html=True,
    )

# ── 大學活動 ──────────────────────────────────────────────────────────────────
with col_act:
    st.markdown("### 大學活動經歷")

    st.markdown(
        '<div class="timeline-item">'
        '<span class="year-badge">2023（大三下）</span>'
        '<h4 style="margin:8px 0 4px 0;color:#7A3B1E">服務性社團</h4>'
        '<ul style="margin:4px 0;color:#555;padding-left:20px">'
        '<li>全國服務性社團評鑑 <b>佳作</b></li>'
        '<li>全國服務性社團評鑑 <b>網路人氣獎</b></li>'
        '<li>全國服務性社團評鑑 <b>社團海報優選</b></li>'
        '<li>服務性社團傳承營 <b>攝影組</b></li>'
        '</ul>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="timeline-item">'
        '<span class="year-badge">2022（大三）</span>'
        '<h4 style="margin:8px 0 4px 0;color:#7A3B1E">服務性社團</h4>'
        '<ul style="margin:4px 0;color:#555;padding-left:20px">'
        '<li>社群每日限動內容企劃與執行</li>'
        '<li>社團粉絲專頁影音內容製作</li>'
        '</ul>'
        '</div>',
        unsafe_allow_html=True,
    )

st.divider()

# ── 獎項彙整 ──────────────────────────────────────────────────────────────────
st.markdown("### 獎項彙整")

awards = [
    ("🥈", "全國服務性社團評鑑 佳作", "2023 全國性競賽"),
    ("❤️", "全國服務性社團評鑑 網路人氣獎", "2023 全國性競賽"),
    ("🎨", "全國服務性社團評鑑 社團海報優選", "2023 平面設計"),
]

cols = st.columns(3)
for col, (icon, title, subtitle) in zip(cols, awards):
    with col:
        st.markdown(
            f'<div class="card" style="text-align:center">'
            f'<div style="font-size:2.5rem">{icon}</div>'
            f'<div style="font-weight:700;color:#7A3B1E;margin:8px 0 4px 0">{title}</div>'
            f'<div style="font-size:0.85rem;color:#888">{subtitle}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
