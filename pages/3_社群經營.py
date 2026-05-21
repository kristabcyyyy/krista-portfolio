import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="社群經營 | Krista", page_icon="📱", layout="wide")
apply_theme()

st.markdown('<p class="section-title">📱 社群經營</p>', unsafe_allow_html=True)

col_img, col_text = st.columns([1, 1], gap="large")

with col_img:
    assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
    img_path = os.path.join(assets_dir, "works_social.png")
    if os.path.exists(img_path):
        st.image(img_path, use_container_width=True, caption="社群每日限動展示")

with col_text:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">2023</span>'
        '<h3 style="color:#7A3B1E;margin:10px 0 6px 0">全國性社團評鑑｜人氣獎</h3>'
        '<p style="color:#555;margin:0">社群每日限動經營</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown("""
**負責內容：**
- 規劃每日社團攝影類內容
- 剪輯短影音、設計動態限時動態
- 內容包含「與小朋友互動」「社員日常」等主題
- 透過視覺化內容吸引更多大眾投票支持

**成果：**
- 獲得**全國服務性社團評鑑 網路人氣獎**
- 粉絲互動率顯著提升
    """)

    tags = ["Instagram", "限時動態", "社群企劃", "影片剪輯", "視覺設計"]
    tags_html = "".join(f'<span class="tag">{t}</span>' for t in tags)
    st.markdown(f'<div>{tags_html}</div>', unsafe_allow_html=True)

st.divider()

st.markdown("### 工作方式")
c1, c2, c3 = st.columns(3)
for col, icon, title, desc in [
    (c1, "📅", "內容規劃", "依照社團活動節奏，提前規劃每週限動主題，確保內容連貫性"),
    (c2, "📸", "素材製作", "親自拍攝、剪輯活動花絮，搭配手工設計圖卡呈現"),
    (c3, "📊", "數據追蹤", "觀察每日限動觸及與互動率，調整內容方向提升成效"),
]:
    with col:
        st.markdown(
            f'<div class="card" style="text-align:center">'
            f'<div style="font-size:2rem">{icon}</div>'
            f'<div style="font-weight:700;color:#7A3B1E;margin:8px 0 4px 0">{title}</div>'
            f'<div style="font-size:0.88rem;color:#666">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
