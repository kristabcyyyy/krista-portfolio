import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="個人簡介 | Krista", page_icon="👩", layout="wide")
apply_theme()

st.markdown('<p class="section-title">👩 個人簡介</p>', unsafe_allow_html=True)

col_left, col_right = st.columns([1, 1.5], gap="large")

with col_left:
    st.markdown(
        '<div class="hero-avatar" style="width:160px;height:160px;font-size:60px">K</div>',
        unsafe_allow_html=True,
    )
    st.markdown("")

    st.markdown(
        '<div class="card">'
        '<h4 style="color:#7A3B1E;margin-top:0">基本資料</h4>'
        '<p>🙋 <b>蔡佩妤 Krista</b></p>'
        '<p>🎂 2002.06.29</p>'
        '<p>📍 台中人</p>'
        '<p>🏫 輔仁大學 統計資訊學系</p>'
        '<p>📧 peiyu0011@gmail.com</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="card">'
        '<h4 style="color:#7A3B1E;margin-top:0">個性特質</h4>'
        '<span class="tag">活躍</span>'
        '<span class="tag">關心他人</span>'
        '<span class="tag">負責任</span>'
        '</div>',
        unsafe_allow_html=True,
    )

with col_right:
    st.markdown("### 關於我")
    st.markdown("""
我是 Krista，來自台中，目前就讀輔仁大學統計資訊學系。

大學期間投入服務性社團，從零開始規劃社群內容、製作平面設計、剪輯活動影片，
帶領社團在**全國性社團評鑑**中獲得佳作、人氣獎與海報優選，
培養了對**視覺呈現、故事敘事、受眾溝通**的敏感度。

畢業後我開始在思考：過去學的統計、資訊背景，能不能跟內容經歷結合？
於是開始學習 **Python、API 串接、自動化、AI 工具**，
試圖成為一個「**懂行銷也懂技術**」的人。

這份作品集，是我到目前為止的所有努力。
    """)

    st.divider()
    st.markdown("### 專長領域")

    skills = [
        ("📱", "社群經營", ["Instagram 內容規劃", "限動企劃", "貼文撰寫", "粉絲專頁管理"]),
        ("🎨", "平面設計", ["海報設計", "簡報製作", "活動背板", "Canva"]),
        ("🎬", "影音剪輯", ["活動紀錄片", "社群短影音", "日常 Vlog"]),
        ("🛠️", "程式技術", ["Python", "R", "Java", "爬蟲", "API 串接", "Streamlit"]),
    ]

    c1, c2 = st.columns(2)
    for i, (icon, title, items) in enumerate(skills):
        col = c1 if i % 2 == 0 else c2
        with col:
            tags = "".join(f'<span class="tag-outline">{t}</span>' for t in items)
            st.markdown(
                f'<div class="card">'
                f'<p style="font-size:1.1rem;margin:0 0 8px 0"><b>{icon} {title}</b></p>'
                f'{tags}'
                f'</div>',
                unsafe_allow_html=True,
            )

    st.divider()
    st.markdown("### 聯絡方式")
    c1, c2 = st.columns(2)
    with c1:
        st.link_button("📸 Instagram @krista_cyy", "https://www.instagram.com/krista_cyy/", use_container_width=True)
    with c2:
        st.link_button("📧 peiyu0011@gmail.com", "mailto:peiyu0011@gmail.com", use_container_width=True)
