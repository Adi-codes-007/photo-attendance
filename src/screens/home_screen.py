import os
import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENT_IMG = os.path.join(BASE_DIR, "..", "assets", "images", "student_portal.jpg")
TEACHER_IMG = os.path.join(BASE_DIR, "..", "assets", "images", "teacher_portal.jpg")


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown('<span style="font-size:0.75rem; font-weight:600; letter-spacing:0.06em; text-transform:uppercase; color:#2997FF;">For Students</span>', unsafe_allow_html=True)
        st.header("Student Portal")
        st.image(STUDENT_IMG, use_container_width=True)
        st.caption("Touchless FaceID check-in, instant QR enrollments & personal attendance insights.")
        if st.button('Enter Student Portal', type='primary', use_container_width=True):
            st.session_state['login_type'] = 'student'
            st.rerun()

    with col2:
        st.markdown('<span style="font-size:0.75rem; font-weight:600; letter-spacing:0.06em; text-transform:uppercase; color:#2997FF;">For Faculty</span>', unsafe_allow_html=True)
        st.header("Teacher Portal")
        st.image(TEACHER_IMG, use_container_width=True)
        st.caption("Multi-face classroom photo scanning, Voice ID roll call, subject management & logs.")
        if st.button('Enter Teacher Portal', type='primary', use_container_width=True):
            st.session_state['login_type'] = 'teacher'
            st.rerun()

    footer_home()