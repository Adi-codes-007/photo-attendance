import streamlit as st


def header_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; margin: 1.5rem 0 2.5rem 0;">
            <div style="display:inline-flex; align-items:center; gap:8px; padding:6px 14px; border-radius:980px; background:rgba(255,255,255,0.08); border:1px solid rgba(255,255,255,0.14); margin-bottom:1.25rem;">
                <img src='{logo_url}' style='height:20px; width:20px; object-fit:contain; border-radius:4px;' />
                <span style="font-size:0.78rem; font-weight:600; letter-spacing:0.06em; text-transform:uppercase; color:#2997FF;">AI Biometric Suite</span>
            </div>
            <h1 style="text-align:center; font-size:clamp(2.6rem, 5.5vw, 4.25rem); font-weight:700; letter-spacing:-0.04em; line-height:1.04; margin:0; background:linear-gradient(180deg, #FFFFFF 0%, #A1A1A6 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">photo_attendance</h1>
            <p style="margin-top:0.85rem; max-width:560px; font-size:1.15rem; font-weight:400; color:#86868B; line-height:1.45; letter-spacing:-0.01em;">
                Precision classroom presence. Instant multi-face recognition and sequential voice biometrics.
            </p>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:flex-start; gap:12px;">
            <div style="width:44px; height:44px; border-radius:12px; background:#000000; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 12px rgba(0,0,0,0.12);">
                <img src='{logo_url}' style='height:28px; width:28px; object-fit:contain; border-radius:6px;' />
            </div>
            <div>
                <h2 style='text-align:left; color:#1D1D1F; margin:0; font-size:1.35rem !important; font-weight:700; letter-spacing:-0.025em; line-height:1.1;'>photo_attendance</h2>
                <span style="font-size:0.78rem; color:#6E6E73; font-weight:500;">Smart Campus Intelligence</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
