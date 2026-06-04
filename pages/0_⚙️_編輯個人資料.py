import streamlit as st
import sys, os
from pathlib import Path
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import apply_theme, load_content, save_content, PROFILE_PHOTO

ASSETS = Path(__file__).parent.parent / "assets"

st.set_page_config(page_title="編輯內容", page_icon="⚙️", layout="wide")
apply_theme()

st.markdown('<p class="section-title">⚙️ 編輯網站內容</p>', unsafe_allow_html=True)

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
    pw_col, _ = st.columns([1, 2])
    with pw_col:
        entered = st.text_input("密碼", type="password", label_visibility="collapsed", placeholder="輸入密碼...")
        if st.button("進入編輯模式", use_container_width=True):
            if entered == correct_pw:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("密碼錯誤")
    st.stop()

st.success("✅ 已進入編輯模式")
if st.button("🔓 登出", type="secondary"):
    st.session_state.authenticated = False
    st.rerun()

c = load_content()

# ── Tabs ──────────────────────────────────────────────────────────────────────
t1, t2, t3, t4, t5 = st.tabs(["👤 個人資料", "🎓 學歷與活動", "🖼️ 作品集", "🛠️ 技術作品", "💼 工作經歷"])

# ════════════════════════════════════════════════════════════════════════════
# TAB 1 — 個人資料
# ════════════════════════════════════════════════════════════════════════════
with t1:
    st.markdown("### 📸 大頭照")
    photo_col, edit_col = st.columns([1, 1.8], gap="large")

    with photo_col:
        if c.get("has_profile_photo") and PROFILE_PHOTO.exists():
            st.image(str(PROFILE_PHOTO), width=200)
        else:
            st.markdown('<div class="hero-avatar" style="width:160px;height:160px;font-size:60px">K</div>', unsafe_allow_html=True)
            st.caption("尚未上傳")

    with edit_col:
        uploaded = st.file_uploader("上傳照片（JPG / PNG，建議正方形）", type=["jpg","jpeg","png"], key="photo_up")
        if uploaded:
            img = Image.open(uploaded).convert("RGB")
            st.caption("裁切預覽（拖曳調整，完成後儲存）")
            from streamlit_cropper import st_cropper
            cropped = st_cropper(img, realtime_update=True, box_color="#A0522D", aspect_ratio=(1,1), key="crop")
            if cropped:
                st.image(cropped.resize((150,150), Image.LANCZOS), width=120, caption="裁切後")
            if st.button("💾 儲存大頭照", type="primary"):
                if cropped:
                    ASSETS.mkdir(exist_ok=True)
                    cropped.resize((400,400), Image.LANCZOS).save(str(PROFILE_PHOTO), "JPEG", quality=90)
                    c["has_profile_photo"] = True
                    save_content(c)
                    st.success("✅ 已儲存！")
                    st.rerun()
        if c.get("has_profile_photo") and PROFILE_PHOTO.exists():
            if st.button("🗑️ 移除大頭照"):
                PROFILE_PHOTO.unlink(missing_ok=True)
                c["has_profile_photo"] = False
                save_content(c)
                st.rerun()

    st.divider()
    st.markdown("### 👤 基本資訊")
    with st.form("f_basic"):
        name     = st.text_input("姓名", value=c["name"])
        tagline  = st.text_input("標語", value=c["tagline"])
        col1,col2 = st.columns(2)
        with col1:
            birthday = st.text_input("生日", value=c["birthday"])
            location = st.text_input("所在地", value=c["location"])
        with col2:
            school   = st.text_input("學校/科系", value=c["school"])
            email    = st.text_input("Email", value=c["email"])
        instagram  = st.text_input("Instagram 連結", value=c["instagram"])
        github     = st.text_input("GitHub 連結（可留空）", value=c.get("github",""))
        traits_str = st.text_input("個性特質（逗號分隔）", value=",".join(c["traits"]))
        if st.form_submit_button("💾 儲存", use_container_width=True):
            c.update({"name":name.strip(),"tagline":tagline.strip(),"birthday":birthday.strip(),
                      "location":location.strip(),"school":school.strip(),"email":email.strip(),
                      "instagram":instagram.strip(),"github":github.strip(),
                      "traits":[t.strip() for t in traits_str.split(",") if t.strip()]})
            save_content(c); st.success("✅ 已儲存！"); st.rerun()

    st.divider()
    st.markdown("### 📝 個人簡介")
    with st.form("f_bio"):
        bio_short = st.text_area("首頁短版", value=c["bio_short"], height=140)
        bio_long  = st.text_area("個人簡介頁長版", value=c["bio_long"], height=220)
        if st.form_submit_button("💾 儲存", use_container_width=True):
            c["bio_short"] = bio_short; c["bio_long"] = bio_long
            save_content(c); st.success("✅ 已儲存！"); st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# TAB 2 — 學歷與活動
# ════════════════════════════════════════════════════════════════════════════
with t2:
    st.markdown("### 學歷")
    education = c.get("education", [])
    with st.form("f_edu"):
        for i, edu in enumerate(education):
            st.markdown(f"**學歷 {i+1}**")
            cols = st.columns([1,1,1,2])
            education[i]["period"] = cols[0].text_input("期間", value=edu["period"], key=f"edu_p{i}")
            education[i]["school"] = cols[1].text_input("學校", value=edu["school"], key=f"edu_s{i}")
            education[i]["dept"]   = cols[2].text_input("科系", value=edu["dept"],   key=f"edu_d{i}")
            education[i]["note"]   = cols[3].text_input("備註", value=edu.get("note",""), key=f"edu_n{i}")
        if st.form_submit_button("💾 儲存學歷", use_container_width=True):
            c["education"] = education; save_content(c); st.success("✅ 已儲存！"); st.rerun()

    st.divider()
    st.markdown("### 大學活動")
    activities = c.get("activities", [])
    with st.form("f_act"):
        for i, act in enumerate(activities):
            st.markdown(f"**活動 {i+1}**")
            c1,c2 = st.columns([1,1])
            activities[i]["period"] = c1.text_input("時期", value=act["period"], key=f"act_p{i}")
            activities[i]["org"]    = c2.text_input("組織", value=act["org"],    key=f"act_o{i}")
            items_str = st.text_area("項目（每行一條）", value="\n".join(act.get("items",[])), key=f"act_i{i}", height=100)
            activities[i]["items"] = [x.strip() for x in items_str.splitlines() if x.strip()]
        if st.form_submit_button("💾 儲存活動", use_container_width=True):
            c["activities"] = activities; save_content(c); st.success("✅ 已儲存！"); st.rerun()

    st.divider()
    st.markdown("### 獎項")
    awards = c.get("awards", [])
    with st.form("f_awards"):
        for i, aw in enumerate(awards):
            cols = st.columns([0.5,2,2])
            awards[i]["icon"]     = cols[0].text_input("圖示", value=aw["icon"],     key=f"aw_ic{i}")
            awards[i]["title"]    = cols[1].text_input("名稱", value=aw["title"],    key=f"aw_t{i}")
            awards[i]["subtitle"] = cols[2].text_input("說明", value=aw["subtitle"], key=f"aw_s{i}")
        if st.form_submit_button("💾 儲存獎項", use_container_width=True):
            c["awards"] = awards; save_content(c); st.success("✅ 已儲存！"); st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# TAB 3 — 作品集
# ════════════════════════════════════════════════════════════════════════════
with t3:
    def image_upload_section(label: str, filename: str):
        img_path = ASSETS / filename
        c1, c2 = st.columns([1, 2])
        with c1:
            if img_path.exists():
                st.image(str(img_path), width=180, caption="目前圖片")
            else:
                st.caption("（尚未上傳）")
        with c2:
            up = st.file_uploader(f"更換 {label}", type=["jpg","jpeg","png"], key=f"img_{filename}")
            if up:
                img = Image.open(up).convert("RGB")
                from streamlit_cropper import st_cropper
                cropped = st_cropper(img, realtime_update=True, box_color="#A0522D", aspect_ratio=None, key=f"crop_{filename}")
                if cropped and st.button(f"💾 儲存 {label}", key=f"save_{filename}"):
                    ASSETS.mkdir(exist_ok=True)
                    cropped.save(str(img_path), "JPEG", quality=90)
                    st.success("✅ 圖片已更新！")
                    st.rerun()

    subtab1, subtab2, subtab3 = st.tabs(["📱 社群經營", "🎨 平面設計", "🎬 影音剪輯"])

    # ── 社群 ──
    with subtab1:
        works = c.get("works_social", [])
        with st.form("f_social"):
            for i, w in enumerate(works):
                st.markdown(f"**作品 {i+1}**")
                works[i]["year"]        = st.text_input("年份", value=w["year"], key=f"soc_y{i}")
                works[i]["title"]       = st.text_input("標題", value=w["title"], key=f"soc_t{i}")
                works[i]["description"] = st.text_area("說明（支援 **Markdown**）", value=w.get("description",""), key=f"soc_d{i}", height=150)
                tags_str = st.text_input("標籤（逗號分隔）", value=",".join(w.get("tags",[])), key=f"soc_tg{i}")
                works[i]["tags"] = [t.strip() for t in tags_str.split(",") if t.strip()]
                st.markdown("---")
            if st.form_submit_button("💾 儲存社群作品文字", use_container_width=True):
                c["works_social"] = works; save_content(c); st.success("✅ 已儲存！"); st.rerun()
        for w in c.get("works_social",[]):
            if w.get("image"):
                st.markdown(f"**更換圖片：{w['title']}**")
                image_upload_section(w["title"], w["image"])

    # ── 平面設計 ──
    with subtab2:
        works = c.get("works_design", [])
        with st.form("f_design"):
            for i, w in enumerate(works):
                st.markdown(f"**作品 {i+1}**")
                col1,col2 = st.columns(2)
                works[i]["year"]        = col1.text_input("年份",   value=w["year"],   key=f"des_y{i}")
                works[i]["title"]       = col2.text_input("標題",   value=w["title"],  key=f"des_t{i}")
                works[i]["subtitle"]    = st.text_input("副標題",   value=w.get("subtitle",""), key=f"des_sub{i}")
                works[i]["description"] = st.text_area("說明",      value=w.get("description",""), key=f"des_d{i}", height=120)
                tags_str = st.text_input("標籤（逗號分隔）",        value=",".join(w.get("tags",[])), key=f"des_tg{i}")
                works[i]["tags"] = [t.strip() for t in tags_str.split(",") if t.strip()]
                st.markdown("---")
            if st.form_submit_button("💾 儲存平面作品文字", use_container_width=True):
                c["works_design"] = works; save_content(c); st.success("✅ 已儲存！"); st.rerun()
        for w in c.get("works_design",[]):
            fname = w.get("image","")
            if fname:
                st.markdown(f"**更換圖片：{w['title']}**")
                image_upload_section(w["title"], fname)
            else:
                st.caption(f"「{w['title']}」目前無圖片（在 JSON 中填入 image 檔名後可上傳）")

    # ── 影音 ──
    with subtab3:
        works = c.get("works_video", [])
        with st.form("f_video"):
            for i, w in enumerate(works):
                st.markdown(f"**作品 {i+1}**")
                col1,col2 = st.columns(2)
                works[i]["year"]        = col1.text_input("年份", value=w["year"],  key=f"vid_y{i}")
                works[i]["title"]       = col2.text_input("標題", value=w["title"], key=f"vid_t{i}")
                works[i]["description"] = st.text_area("說明", value=w.get("description",""), key=f"vid_d{i}", height=120)
                tags_str = st.text_input("標籤（逗號分隔）", value=",".join(w.get("tags",[])), key=f"vid_tg{i}")
                works[i]["tags"] = [t.strip() for t in tags_str.split(",") if t.strip()]
                st.markdown("---")
            if st.form_submit_button("💾 儲存影音作品文字", use_container_width=True):
                c["works_video"] = works; save_content(c); st.success("✅ 已儲存！"); st.rerun()
        for w in c.get("works_video",[]):
            fname = w.get("image","")
            if fname:
                st.markdown(f"**更換圖片：{w['title']}**")
                image_upload_section(w["title"], fname)


# ════════════════════════════════════════════════════════════════════════════
# TAB 4 — 技術作品
# ════════════════════════════════════════════════════════════════════════════
with t4:
    projects = c.get("tech_projects", [])
    with st.form("f_tech"):
        for i, p in enumerate(projects):
            st.markdown(f"**專案 {i+1}**")
            col1,col2 = st.columns([1,3])
            projects[i]["year"]        = col1.text_input("年份", value=p["year"], key=f"tech_y{i}")
            projects[i]["title"]       = col2.text_input("標題", value=p["title"], key=f"tech_t{i}")
            projects[i]["description"] = st.text_area("說明", value=p.get("description",""), key=f"tech_d{i}", height=120)
            pipe_str = st.text_input("系統流程（逗號分隔）", value=",".join(p.get("pipeline",[])), key=f"tech_pi{i}")
            tags_str = st.text_input("技術標籤（逗號分隔）", value=",".join(p.get("tags",[])),     key=f"tech_tg{i}")
            projects[i]["pipeline"] = [x.strip() for x in pipe_str.split(",") if x.strip()]
            projects[i]["tags"]     = [x.strip() for x in tags_str.split(",") if x.strip()]
            st.markdown("---")
        if st.form_submit_button("💾 儲存技術作品", use_container_width=True):
            c["tech_projects"] = projects; save_content(c); st.success("✅ 已儲存！"); st.rerun()

    st.divider()
    st.markdown("### 學習中的技術")
    learning = c.get("learning", [])
    with st.form("f_learning"):
        for i, item in enumerate(learning):
            col1,col2,col3 = st.columns([0.5,1,3])
            learning[i]["icon"]  = col1.text_input("圖示", value=item["icon"],  key=f"lrn_ic{i}")
            learning[i]["title"] = col2.text_input("名稱", value=item["title"], key=f"lrn_t{i}")
            learning[i]["desc"]  = col3.text_input("說明", value=item["desc"],  key=f"lrn_d{i}")
        if st.form_submit_button("💾 儲存學習項目", use_container_width=True):
            c["learning"] = learning; save_content(c); st.success("✅ 已儲存！"); st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# TAB 5 — 工作經歷
# ════════════════════════════════════════════════════════════════════════════
with t5:
    experience = c.get("experience", [])

    # ── 刪除按鈕（form 外）──
    for i, job in enumerate(experience):
        col_label, col_del = st.columns([5, 1])
        col_label.markdown(f"**工作 {i+1}：{job.get('company','')} — {job.get('title','')}**")
        if col_del.button("🗑️ 刪除", key=f"del_exp_{i}"):
            experience.pop(i)
            c["experience"] = experience
            save_content(c)
            st.rerun()

    # ── 新增按鈕 ──
    if st.button("➕ 新增工作經歷", type="secondary"):
        experience.append({"period": "", "company": "", "title": "", "desc": "", "tags": []})
        c["experience"] = experience
        save_content(c)
        st.rerun()

    st.divider()

    # ── 編輯表單 ──
    with st.form("f_exp"):
        for i, job in enumerate(experience):
            st.markdown(f"**工作 {i+1}**")
            col1, col2, col3 = st.columns([1, 1.5, 1.5])
            experience[i]["period"]  = col1.text_input("期間",   value=job["period"],          key=f"exp_p{i}")
            experience[i]["company"] = col2.text_input("公司",   value=job["company"],         key=f"exp_c{i}")
            experience[i]["title"]   = col3.text_input("職稱",   value=job["title"],           key=f"exp_ti{i}")
            experience[i]["desc"]    = st.text_area("工作內容",  value=job.get("desc",""),     key=f"exp_d{i}", height=100)
            tags_str = st.text_input("標籤（逗號分隔）",         value=",".join(job.get("tags",[])), key=f"exp_tg{i}")
            experience[i]["tags"] = [t.strip() for t in tags_str.split(",") if t.strip()]
            st.markdown("---")
        if st.form_submit_button("💾 儲存所有工作經歷", use_container_width=True):
            c["experience"] = experience; save_content(c); st.success("✅ 已儲存！"); st.rerun()

st.divider()
st.info(
    "儲存後只更新本機。推上線上版：\n\n"
    "```\ncd ~/Desktop/claude\\ code/portfolio\n"
    "git add .\ngit commit -m 'update content'\ngit push\n```",
    icon="💡",
)
