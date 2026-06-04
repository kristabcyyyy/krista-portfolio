import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content, show_avatar

st.set_page_config(page_title="個人簡介 | Krista", page_icon="👩", layout="wide")
apply_theme()

c = load_content()

st.markdown('<p class="section-title">👩 個人簡介</p>', unsafe_allow_html=True)

col_left, col_right = st.columns([1, 1.5], gap="large")

with col_left:
    show_avatar(160)
    st.markdown("")

    info_rows = [
        ("🙋", f"<b>{c['name']}</b>"),
        ("🎂", c["birthday"]),
        ("📍", c["location"]),
        ("🏫", c["school"]),
        ("📧", c["email"]),
    ]
    rows_html = "".join(f'<p>{"icon"} {text}</p>'.replace("icon", icon) for icon, text in info_rows)
    st.markdown(
        f'<div class="card"><h4 style="color:#7A3B1E;margin-top:0">基本資料</h4>{rows_html}</div>',
        unsafe_allow_html=True,
    )

    traits_html = "".join(f'<span class="tag">{t}</span>' for t in c["traits"])
    st.markdown(
        f'<div class="card"><h4 style="color:#7A3B1E;margin-top:0">個性特質</h4>{traits_html}</div>',
        unsafe_allow_html=True,
    )

with col_right:
    st.markdown("### 關於我")
    st.markdown(c["bio_long"])

    st.divider()
    st.markdown("### 專長領域")

    skills = [
        ("📱", "社群經營", ["Instagram 內容規劃", "限時動態企劃", "貼文撰寫", "粉絲專頁管理"]),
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
    b1, b2 = st.columns(2)
    with b1:
        ig_handle = c["instagram"].rstrip("/").split("/")[-1]
        st.link_button(f"📸 Instagram @{ig_handle}", c["instagram"], use_container_width=True)
    with b2:
        st.link_button(f"📧 {c['email']}", f"mailto:{c['email']}", use_container_width=True)
