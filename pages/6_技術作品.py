import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="技術作品 | Krista", page_icon="🛠️", layout="wide")
apply_theme()

st.markdown('<p class="section-title">🛠️ 技術作品</p>', unsafe_allow_html=True)

st.info("📌 這是我轉往技術方向後的學習成果，目前持續更新中！", icon="🚀")

# ── 作品 1：Threads 旅遊聯盟行銷機器人 ──────────────────────────────────────
st.markdown("### 作品 1 ── Threads 旅遊自動發文機器人")
col1, col2 = st.columns([1.5, 1], gap="large")

with col1:
    st.markdown(
        '<div class="card">'
        '<span class="year-badge">2025</span>'
        '<h4 style="color:#7A3B1E;margin:10px 0 8px 0">凱絲旅遊小資女 – 自動化 Threads 發文系統</h4>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("""
**專案說明：**

以自媒體旅遊帳號「凱絲旅遊小資女」(@tripwithkrista) 為基礎，
開發自動抓取機票資訊、用 Claude AI 生成情感化文案，
並自動發佈到 Threads 的完整 pipeline。

**技術亮點：**
- 串接 Trip.com 聯盟行銷 API 抓取即時機票資訊
- 用 Claude API (claude-sonnet) 生成符合「小資女朋友推薦」語氣的文案
- 自動化排程發文（含正文 + 回覆串）
- 處理 Threads API OAuth 認證流程

**學到的技術：**
    """)
    tech_tags = ["Python", "Claude API", "Threads API", "OAuth 2.0", "async/await", "排程自動化"]
    st.markdown("".join(f'<span class="tag">{t}</span>' for t in tech_tags), unsafe_allow_html=True)

with col2:
    st.markdown(
        '<div class="card" style="text-align:center">'
        '<div style="font-size:3rem">✈️</div>'
        '<h4 style="color:#7A3B1E">系統架構</h4>'
        '<div style="text-align:left;font-size:0.9rem;color:#555;line-height:2">'
        '1️⃣ 抓取機票資料<br>'
        '2️⃣ Claude 生成文案<br>'
        '3️⃣ 自動發 Threads 貼文<br>'
        '4️⃣ 自動回覆聯盟連結<br>'
        '5️⃣ 排程定時執行'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

st.divider()

# ── 作品 2：本作品集 ──────────────────────────────────────────────────────────
st.markdown("### 作品 2 ── 這個作品集網站本身")

st.markdown(
    '<div class="card">'
    '<span class="year-badge">2025</span>'
    '<h4 style="color:#7A3B1E;margin:10px 0 8px 0">個人作品集 Streamlit 網站</h4>'
    '<p style="color:#555">你現在看到的這個網站，就是用 Python + Streamlit 寫的！</p>'
    '</div>',
    unsafe_allow_html=True,
)
st.markdown("""
**技術細節：**
- 用 **Streamlit** 建立多頁面網頁應用
- 自訂 CSS 複刻 Canva 暖色系設計風格
- 部署到 **Streamlit Cloud** 並連結 GitHub 自動更新

**工具：**
""")
tags2 = ["Python", "Streamlit", "CSS", "GitHub", "Streamlit Cloud"]
st.markdown("".join(f'<span class="tag">{t}</span>' for t in tags2), unsafe_allow_html=True)

st.divider()

# ── 學習中的技術 ──────────────────────────────────────────────────────────────
st.markdown("### 目前正在學習 🌱")

learning = [
    ("🐍", "Python", "爬蟲、API 串接、自動化腳本，持續累積實作經驗"),
    ("🤖", "AI 工具應用", "Claude API、Prompt Engineering，把 AI 整合進實際專案"),
    ("📊", "數據分析", "統計背景 + Python pandas / matplotlib，目標數據視覺化"),
    ("🌐", "Web 開發", "Streamlit → 未來目標 Next.js + TypeScript"),
]

c1, c2 = st.columns(2)
for i, (icon, title, desc) in enumerate(learning):
    col = c1 if i % 2 == 0 else c2
    with col:
        st.markdown(
            f'<div class="card">'
            f'<p style="font-size:1.1rem;font-weight:700;margin:0 0 6px 0;color:#7A3B1E">{icon} {title}</p>'
            f'<p style="color:#666;font-size:0.9rem;margin:0">{desc}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )
