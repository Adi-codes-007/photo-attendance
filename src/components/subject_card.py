import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#FFFFFF; padding:1.5rem; border-radius:20px; border:1px solid rgba(0,0,0,0.08); box-shadow:0 4px 20px rgba(0,0,0,0.04); margin-bottom:0.85rem;">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; margin-bottom:0.75rem;">
                <h3 style="margin:0; color:#1D1D1F; font-size:1.25rem; font-weight:600; letter-spacing:-0.02em;">{name}</h3>
                <span style="background:rgba(0,113,227,0.1); color:#0071E3; padding:4px 10px; border-radius:980px; font-size:0.78rem; font-weight:600; white-space:nowrap;">{code}</span>
            </div>
            <p style="color:#6E6E73; font-size:0.88rem; margin:0 0 1rem 0; font-weight:400;">Section {section}</p>
    """

    if stats:
        html += '<div style="display:flex; gap:8px; flex-wrap:wrap;">'
        for icon, label, value in stats:
            html += (
                f'<div style="background:#F5F5F7; color:#1D1D1F; padding:6px 12px; '
                f'border-radius:12px; font-size:0.85rem; border:1px solid rgba(0,0,0,0.04);">'
                f'{icon} <b>{value}</b> <span style="color:#6E6E73;">{label}</span></div>'
            )
        html += "</div>"

    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
