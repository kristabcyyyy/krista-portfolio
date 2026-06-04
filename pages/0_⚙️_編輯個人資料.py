import streamlit as st
import sys, os
from pathlib import Path
from PIL import Image
import io

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content, save_content, PROFILE_PHOTO

st.set_page_config(page_title="編輯個人資料", page_icon="⚙️", layout="wide")
apply_theme()

st.markdown('<p class="section-title">⚙️ 編輯個人資料</p>', unsafe_allow_html=True)

# ── 密碼驗證 ──────────────────────────────────────────────────────────────────
try:
    correct_pw = st.secrets["EDIT_PASSWORD"]
except Exception:
    correct_pw = "krista2025"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown(
        '<div class="card" style="max-width:400px;margin:auto;text-align:center">'
        '<div style="font-size:2.5rem">🔒</div>'
        '<h3 style="color:#7A3B1E">請輸入編輯密碼</h3>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("")
    pw_col, _ = st.columns([1, 2])
    with pw_col:
        entered = st.text_input("密碼", type="password", label_visibility="collapsed", placeholder="輸入密碼...")
        if st.button("進入編輯模式", use_container_width=True):
            if entered == correct_pw:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("密碼錯誤，請再試一次")
    st.stop()

# ── 已驗證 ────────────────────────────────────────────────────────────────────
st.success("✅ 已進入編輯模式")
if st.button("🔓 登出編輯模式", type="secondary"):
    st.session_state.authenticated = False
    st.rerun()

c = load_content()

st.divider()

# ── 大頭照（含裁切） ──────────────────────────────────────────────────────────
st.markdown("### 📸 大頭照")

photo_col, edit_col = st.columns([1, 1.8], gap="large")

with photo_col:
    st.markdown("**目前大頭照**")
    if c.get("has_profile_photo") and PROFILE_PHOTO.exists():
        st.image(str(PROFILE_PHOTO), width=200)
    else:
        st.markdown(
            '<div class="hero-avatar" style="width:180px;height:180px;font-size:72px">K</div>',
            unsafe_allow_html=True,
        )
        st.caption("尚未上傳照片")

with edit_col:
    uploaded = st.file_uploader(
        "上傳照片（JPG / PNG）",
        type=["jpg", "jpeg", "png"],
        key="photo_upload",
    )

    if uploaded:
        img = Image.open(uploaded).convert("RGB")

        st.markdown("**裁切預覽**")
        st.caption("拖曳調整裁切範圍，完成後按「儲存大頭照」")

        # 用 streamlit-cropper 做互動裁切
        from streamlit_cropper import st_cropper
        cropped = st_cropper(
            img,
            realtime_update=True,
            box_color="#A0522D",
            aspect_ratio=(1, 1),
            key="cropper",
        )

        # 預覽裁切結果
        if cropped:
            preview = cropped.resize((200, 200), Image.LANCZOS)
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown("**裁切後預覽**")
                st.image(preview, width=150)

        if st.button("💾 儲存大頭照", type="primary", use_container_width=True):
            if cropped:
                final = cropped.resize((400, 400), Image.LANCZOS)
                PROFILE_PHOTO.parent.mkdir(exist_ok=True)
                final.save(str(PROFILE_PHOTO), "JPEG", quality=90)
                c["has_profile_photo"] = True
                save_content(c)
                st.success("✅ 大頭照已儲存！")
                st.rerun()

    if c.get("has_profile_photo") and PROFILE_PHOTO.exists():
        if st.button("🗑️ 移除大頭照", type="secondary"):
            PROFILE_PHOTO.unlink(missing_ok=True)
            c["has_profile_photo"] = False
            save_content(c)
            st.rerun()

st.divider()

# ── 基本資訊 ──────────────────────────────────────────────────────────────────
st.markdown("### 👤 基本資訊")

with st.form("basic_info"):
    name     = st.text_input("姓名", value=c["name"])
    tagline  = st.text_input("標語（顯示在姓名下方）", value=c["tagline"])

    col1, col2 = st.columns(2)
    with col1:
        birthday = st.text_input("生日", value=c["birthday"])
        location = st.text_input("所在地", value=c["location"])
    with col2:
        school   = st.text_input("學校 / 科系", value=c["school"])
        email    = st.text_input("Email", value=c["email"])

    instagram  = st.text_input("Instagram 連結", value=c["instagram"])
    github     = st.text_input("GitHub 連結（沒有可留空）", value=c.get("github", ""))
    traits_str = st.text_input(
        "個性特質（逗號分隔，例如：活躍,關心他人,負責任）",
        value=",".join(c["traits"]),
    )

    if st.form_submit_button("💾 儲存基本資訊", use_container_width=True):
        c.update({
            "name":      name.strip(),
            "tagline":   tagline.strip(),
            "birthday":  birthday.strip(),
            "location":  location.strip(),
            "school":    school.strip(),
            "email":     email.strip(),
            "instagram": instagram.strip(),
            "github":    github.strip(),
            "traits":    [t.strip() for t in traits_str.split(",") if t.strip()],
        })
        save_content(c)
        st.success("✅ 基本資訊已儲存！")
        st.rerun()

st.divider()

# ── 個人簡介文字 ──────────────────────────────────────────────────────────────
st.markdown("### 📝 個人簡介文字")

with st.form("bio_form"):
    st.caption("首頁短版（支援 **粗體**，換行請空一行）")
    bio_short = st.text_area("首頁短版", value=c["bio_short"], height=150)
    st.caption("個人簡介頁長版")
    bio_long  = st.text_area("長版簡介", value=c["bio_long"],  height=250)

    if st.form_submit_button("💾 儲存簡介文字", use_container_width=True):
        c["bio_short"] = bio_short
        c["bio_long"]  = bio_long
        save_content(c)
        st.success("✅ 簡介文字已儲存！")
        st.rerun()

st.divider()

# ── 推上 GitHub 說明 ──────────────────────────────────────────────────────────
st.markdown("### 🚀 更新到線上網站")
st.info(
    "儲存後只更新本機，要讓線上版更新請在終端機執行：\n\n"
    "```\n"
    "cd ~/Desktop/claude\\ code/portfolio\n"
    "git add content.json assets/profile.jpg\n"
    "git commit -m 'update profile'\n"
    "git push\n"
    "```",
    icon="💡",
)
