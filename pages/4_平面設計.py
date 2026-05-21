import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="平面設計 | Krista", page_icon="🎨", layout="wide")
apply_theme()

st.markdown('<p class="section-title">🎨 平面設計</p>', unsafe_allow_html=True)

assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# ── 作品 1：海報設計 ──────────────────────────────────────────────────────────
st.markdown("### 作品 1 ── 全國社團評鑑｜社團海報")
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    img_path = os.path.join(assets_dir, "works_design1.png")
    if os.path.exists(img_path):
        st.image(img_path, use_container_width=True)

with col2:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">2023</span>'
        '<h4 style="color:#7A3B1E;margin:10px 0 4px 0">全國性社團評鑑｜海報優選</h4>'
        '<p style="color:#555">負責製作社團對外宣傳海報</p>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("""
**負責內容：**
- 獨立設計社團宣傳海報
- 視覺風格符合社團定位
- 同步製作社群粉絲專頁宣傳圖卡

**成果：**
- 獲得**全國服務性社團評鑑 社團海報優選**
- 成功吸引輔大學生投票支持
    """)
    tags = ["Canva", "海報設計", "視覺排版", "品牌視覺"]
    st.markdown("".join(f'<span class="tag">{t}</span>' for t in tags), unsafe_allow_html=True)

st.divider()

# ── 作品 2：簡報製作 ──────────────────────────────────────────────────────────
st.markdown("### 作品 2 ── 全國社團評鑑｜比賽簡報")
col3, col4 = st.columns([1, 1], gap="large")

with col3:
    img_path2 = os.path.join(assets_dir, "works_design2.png")
    if os.path.exists(img_path2):
        st.image(img_path2, use_container_width=True)

with col4:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">2023</span>'
        '<h4 style="color:#7A3B1E;margin:10px 0 4px 0">全國性社團評鑑｜主講人簡報</h4>'
        '<p style="color:#555">負責製作全國評鑑比賽簡報</p>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("""
**負責內容：**
- 在短短 5 分鐘內，以視覺化簡報帶出社團的活動內容與理念
- 整合文字、圖片、數據，讓評審快速理解社團價值
- 最終協助社團獲得佳作

**工具：**
    """)
    tags2 = ["PowerPoint", "Canva", "視覺化敘事", "簡報設計"]
    st.markdown("".join(f'<span class="tag">{t}</span>' for t in tags2), unsafe_allow_html=True)

st.divider()

# ── 作品 3：通識課繪本 ──────────────────────────────────────────────────────────
st.markdown("### 作品 3 ── 通識課｜繪本與劇場")
st.markdown(
    '<div class="card">'
    '<span class="year-badge">2024</span>'
    '<h4 style="color:#7A3B1E;margin:10px 0 4px 0">通識課：繪本與劇場｜繪本圖畫負責人</h4>'
    '<p style="color:#555">期末報告需要發想繪本劇情，除了需要演出以外，也要親自製作一本繪本。</p>'
    '</div>',
    unsafe_allow_html=True,
)
st.markdown("""
**負責內容：**
- 自主發想繪本故事劇情
- 手繪 / 設計繪本插圖
- 搭配劇場演出的視覺呈現
""")
tags3 = ["繪本設計", "插畫", "手繪", "創意發想"]
st.markdown("".join(f'<span class="tag">{t}</span>' for t in tags3), unsafe_allow_html=True)
