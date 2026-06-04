import streamlit as st
from utils import apply_theme, load_content, show_avatar

c = load_content()

st.set_page_config(
    page_title=f"{c['name']} | 個人作品集",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

# 導覽按鈕 CSS
st.markdown("""
<style>
div[data-testid="stButton"] > button {
    background: rgba(255,255,255,0.65);
    border-radius: 14px;
    padding: 18px 12px;
    box-shadow: 0 2px 10px rgba(122,59,30,0.08);
    border: 1px solid #E0D5C5;
    color: #7A3B1E;
    font-weight: 600;
    width: 100%;
    height: 120px;
    white-space: pre-wrap;
    font-size: 0.95rem;
    transition: box-shadow 0.2s, border-color 0.2s;
}
div[data-testid="stButton"] > button:hover {
    box-shadow: 0 4px 18px rgba(122,59,30,0.18);
    border-color: #C09A5B;
    background: rgba(255,255,255,0.9);
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
col_avatar, col_intro = st.columns([1, 2.5], gap="large")

with col_avatar:
    show_avatar(180)

with col_intro:
    st.markdown(f"# {c['name']}")
    st.markdown(
        f'<p style="font-size:1.2rem;color:#A0522D;margin-top:-12px">{c["tagline"]}</p>',
        unsafe_allow_html=True,
    )
    st.markdown(c["bio_short"])

    col_a, col_b = st.columns(2)
    with col_a:
        ig_handle = c["instagram"].rstrip("/").split("/")[-1]
        st.link_button(f"📸 Instagram @{ig_handle}", c["instagram"], use_container_width=True)
    with col_b:
        st.link_button(f"📧 {c['email']}", f"mailto:{c['email']}", use_container_width=True)

st.divider()

# ── Quick stats ───────────────────────────────────────────────────────────────
s1, s2, s3, s4 = st.columns(4)
for col, num, label in [
    (s1, "3+", "社群 / 平面 / 影音作品"),
    (s2, "1", "全國性社團評鑑獎項"),
    (s3, "3", "兼職工作經驗"),
    (s4, "2025", "持續學習中 🚀"),
]:
    with col:
        st.markdown(
            f'<div class="card" style="text-align:center">'
            f'<div style="font-size:2.2rem;font-weight:700;color:#A0522D">{num}</div>'
            f'<div style="font-size:0.88rem;color:#666">{label}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.divider()

# ── Navigation cards（可點擊按鈕） ────────────────────────────────────────────
st.markdown("## 作品集導覽")

sections = [
    ("👩", "個人簡介",   "背景、個性、技能",       "pages/1_個人簡介.py"),
    ("🎓", "學歷與活動", "求學歷程與社團成就",     "pages/2_學歷與活動.py"),
    ("🎓", "大學時期作品","社群・平面・影音",       "pages/3_大學時期作品.py"),
    ("🛠️", "技術作品",  "Python・AI・自動化",     "pages/6_技術作品.py"),
    ("💼", "工作經歷",   "兼職實戰經驗",           "pages/7_工作經歷.py"),
]

row1 = st.columns(3)
row2 = st.columns(2)

for i, (icon, title, desc, page_path) in enumerate(sections):
    target_col = row1[i] if i < 3 else row2[i - 3]
    with target_col:
        if st.button(f"{icon}\n\n{title}\n{desc}", key=f"nav_{i}", use_container_width=True):
            st.switch_page(page_path)
