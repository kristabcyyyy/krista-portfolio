import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="影音剪輯 | Krista", page_icon="🎬", layout="wide")
apply_theme()

st.markdown('<p class="section-title">🎬 影音剪輯</p>', unsafe_allow_html=True)

assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# ── 作品 1：社團傳承營 ──────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    img_path = os.path.join(assets_dir, "works_video.png")
    if os.path.exists(img_path):
        st.image(img_path, use_container_width=True)

with col2:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">2023</span>'
        '<h4 style="color:#7A3B1E;margin:10px 0 4px 0">社團傳承營｜攝影組 & 影音組</h4>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("""
**負責內容：**
- 傳承營活動全程拍攝與記錄
- 剪輯活動集錦影片
- 製作社員祝福影片
- 拍攝關宣組背板紀錄

**風格：**溫暖紀錄風，捕捉社員互動的真實瞬間
    """)
    tags = ["影片剪輯", "活動紀錄", "社群影音", "拍攝剪接"]
    st.markdown("".join(f'<span class="tag">{t}</span>' for t in tags), unsafe_allow_html=True)

st.divider()

# ── 作品 2：日常影片 ──────────────────────────────────────────────────────────
st.markdown("### 日常影片創作")

c1, c2 = st.columns(2)
with c1:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">2024</span>'
        '<h4 style="color:#7A3B1E;margin:10px 0 4px 0">策劃萬聖節活動 & 紀錄</h4>'
        '<p style="color:#555">適逢萬聖節，邀請同事一起舉辦萬聖趴，並紀錄大家的精心打扮 🩷</p>'
        '<p style="font-size:0.85rem;color:#888">自主策劃 → 執行 → 拍攝 → 剪輯</p>'
        '</div>',
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">持續中</span>'
        '<h4 style="color:#7A3B1E;margin:10px 0 4px 0">更多影音作品</h4>'
        '<p style="color:#555">更多日常創作與影音作品在我的 Instagram！</p>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("")
    st.link_button(
        "📸 前往 Instagram 看更多 @krista_cyy",
        "https://www.instagram.com/krista_cyy/",
        use_container_width=True,
    )

st.divider()

# ── 工具 & 風格 ──────────────────────────────────────────────────────────────
st.markdown("### 使用工具與風格")
cols = st.columns(3)
for col, icon, title, desc in [
    (cols[0], "✂️", "剪輯工具", "CapCut / 剪映\n手機端高效剪輯"),
    (cols[1], "🎵", "影片風格", "溫暖日系紀錄風\n自然不做作"),
    (cols[2], "📲", "主要平台", "Instagram Reels\n社群短影音"),
]:
    with col:
        st.markdown(
            f'<div class="card" style="text-align:center">'
            f'<div style="font-size:2rem">{icon}</div>'
            f'<div style="font-weight:700;color:#7A3B1E;margin:8px 0 4px 0">{title}</div>'
            f'<div style="font-size:0.85rem;color:#666;white-space:pre-line">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
