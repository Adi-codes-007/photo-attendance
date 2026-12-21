import streamlit as st


def footer_home():
    st.markdown("""
        <div style="margin-top:3rem; padding-top:1.5rem; border-top:1px solid rgba(255,255,255,0.1); display:flex; justify-content:center; align-items:center;">
            <p style="font-size:0.8rem; color:#86868B; text-align:center; margin:0; letter-spacing:-0.01em;">
                Copyright &copy; 2026 photo_attendance AI. All rights reserved. &bull; FaceID &amp; Voice Biometrics
            </p>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="margin-top:3rem; padding-top:1.25rem; border-top:1px solid rgba(0,0,0,0.08); display:flex; justify-content:center; align-items:center;">
            <p style="font-size:0.8rem; color:#6E6E73; text-align:center; margin:0; letter-spacing:-0.01em;">
                Copyright &copy; 2026 photo_attendance AI. All rights reserved. &bull; Smart Campus Attendance System
            </p>
        </div>
    """, unsafe_allow_html=True)
