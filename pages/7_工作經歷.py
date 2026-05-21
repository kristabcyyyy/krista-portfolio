import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme

st.set_page_config(page_title="工作經歷 | Krista", page_icon="💼", layout="wide")
apply_theme()

st.markdown('<p class="section-title">💼 工作經歷</p>', unsafe_allow_html=True)

# ── 兼職 Timeline ──────────────────────────────────────────────────────────────
st.markdown("### 兼職經歷")

jobs = [
    {
        "period": "2022/04",
        "company": "雙美牙醫",
        "title": "牙醫助理",
        "desc": "協助診所日常行政流程，負責病患接待、診間協助與行政事務，培養了細心負責的工作態度與團隊合作能力。",
        "tags": ["行政", "客服", "團隊合作"],
    },
    {
        "period": "2021/05",
        "company": "Nuttea",
        "title": "吧檯人員",
        "desc": "在飲料店擔任吧檯，負責飲品製作、現場服務與訂單處理，高峰時段需快速準確完成多筆訂單。",
        "tags": ["服務業", "效率", "多工處理"],
    },
    {
        "period": "2020/12",
        "company": "補習班",
        "title": "助教",
        "desc": "協助課堂教學、批改作業、輔導學生學習，培養了耐心溝通與教學講解能力。",
        "tags": ["教學", "溝通", "輔導"],
    },
]

for job in jobs:
    tags_html = "".join(f'<span class="tag-outline">{t}</span>' for t in job["tags"])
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

# ── 從工作中學到的 ──────────────────────────────────────────────────────────────
st.markdown("### 從這些經歷中學到什麼？")

cols = st.columns(3)
for col, icon, title, desc in [
    (cols[0], "🤝", "面對不同的人", "從學生、客人到診所病患，學會快速理解對方需求，調整溝通方式"),
    (cols[1], "⚡", "壓力下的效率", "尖峰時段的高壓環境，練就了快速反應與多工處理能力"),
    (cols[2], "🎯", "責任感", "每個工作都要做到位，養成做事細心、不敷衍的習慣"),
]:
    with col:
        st.markdown(
            f'<div class="card" style="text-align:center">'
            f'<div style="font-size:2.2rem">{icon}</div>'
            f'<div style="font-weight:700;color:#7A3B1E;margin:8px 0 6px 0">{title}</div>'
            f'<div style="font-size:0.88rem;color:#666">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.divider()
st.markdown("### 聯絡我")
st.markdown("如果你有任何合作機會或想進一步了解，歡迎聯繫！")
c1, c2 = st.columns(2)
with c1:
    st.link_button("📸 Instagram @krista_cyy", "https://www.instagram.com/krista_cyy/", use_container_width=True)
with c2:
    st.link_button("📧 peiyu0011@gmail.com", "mailto:peiyu0011@gmail.com", use_container_width=True)
