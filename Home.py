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

# ── Navigation cards ──────────────────────────────────────────────────────────
st.markdown("## 作品集導覽")
st.caption("使用左側選單瀏覽各分頁")

sections = [
    ("👩", "個人簡介", "背景、個性、技能"),
    ("🎓", "學歷與活動", "求學歷程與社團成就"),
    ("📱", "社群經營", "全國評鑑人氣獎企劃"),
    ("🎨", "平面設計", "海報、簡報、背板"),
    ("🎬", "影音剪輯", "活動紀錄與日常短片"),
    ("🛠️", "技術作品", "Python・AI・自動化"),
    ("💼", "工作經歷", "兼職實戰經驗"),
]

row1 = st.columns(4)
row2 = st.columns(3)

for i, (icon, title, desc) in enumerate(sections):
    target_col = row1[i] if i < 4 else row2[i - 4]
    with target_col:
        st.markdown(
            f'<div class="nav-card">'
            f'<div style="font-size:2rem">{icon}</div>'
            f'<div style="font-weight:700;color:#7A3B1E;margin-top:6px">{title}</div>'
            f'<div style="font-size:0.8rem;color:#888;margin-top:4px">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
