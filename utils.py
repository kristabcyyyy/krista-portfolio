import streamlit as st

CSS = """
<style>
    .stApp { background-color: #F5F0E8; }
    [data-testid="stSidebar"] {
        background-color: #EDE8DC;
        border-right: 1px solid #D4C9B0;
    }
    h1, h2, h3 { color: #7A3B1E; }
    .card {
        background: rgba(255,255,255,0.65);
        border-radius: 14px;
        padding: 20px 24px;
        box-shadow: 0 2px 10px rgba(122,59,30,0.08);
        border: 1px solid #E0D5C5;
        margin-bottom: 16px;
    }
    .tag {
        display: inline-block;
        background: #A0522D;
        color: white;
        padding: 3px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        margin: 2px;
    }
    .tag-outline {
        display: inline-block;
        border: 1.5px solid #A0522D;
        color: #A0522D;
        padding: 3px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        margin: 2px;
    }
    .section-title {
        font-size: 1.9rem;
        font-weight: 700;
        color: #7A3B1E;
        border-bottom: 2px solid #C09A5B;
        padding-bottom: 8px;
        margin-bottom: 24px;
    }
    .timeline-item {
        border-left: 3px solid #C09A5B;
        padding: 4px 0 4px 16px;
        margin-bottom: 24px;
    }
    .year-badge {
        display: inline-block;
        background: #A0522D;
        color: white;
        padding: 2px 12px;
        border-radius: 6px;
        font-size: 0.85rem;
        font-weight: bold;
        margin-bottom: 6px;
    }
    .award-badge {
        display: inline-block;
        background: #C09A5B;
        color: white;
        padding: 4px 14px;
        border-radius: 8px;
        font-size: 0.88rem;
        margin: 3px;
    }
    .nav-card {
        background: rgba(255,255,255,0.65);
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 2px 10px rgba(122,59,30,0.08);
        border: 1px solid #E0D5C5;
        text-align: center;
        height: 130px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .hero-avatar {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        background: linear-gradient(135deg, #C09A5B, #7A3B1E);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 72px;
        color: white;
        font-weight: bold;
        box-shadow: 0 6px 24px rgba(122,59,30,0.25);
        margin: auto;
    }
</style>
"""

def apply_theme():
    st.markdown(CSS, unsafe_allow_html=True)
