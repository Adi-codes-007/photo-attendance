import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background: radial-gradient(ellipse 80% 50% at 50% 0%, rgba(0, 113, 227, 0.16), transparent 65%),
                            #000000 !important;
                color: #F5F5F7 !important;
            }

            .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
                color: #F5F5F7 !important;
            }

            .stApp [data-testid="stCaptionContainer"],
            .stApp [data-testid="stCaptionContainer"] p {
                color: #A1A1A6 !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
                background: linear-gradient(180deg, #1D1D1F 0%, #141416 100%) !important;
                border: 1px solid rgba(255, 255, 255, 0.12) !important;
                padding: 2rem !important;
                border-radius: 28px !important;
                box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55) !important;
                transition: transform 0.35s cubic-bezier(0.25, 1, 0.5, 1), border-color 0.35s ease !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:hover {
                transform: translateY(-4px);
                border-color: rgba(41, 151, 255, 0.45) !important;
            }

            .stApp div[data-testid="stColumn"] img {
                border-radius: 18px !important;
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background: #F5F5F7 !important;
                color: #1D1D1F !important;
            }

            .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
                color: #1D1D1F !important;
            }

            .stApp img {
                border-radius: 18px !important;
            }

            .stApp [data-testid="stVerticalBlockBorderWrapper"] {
                background-color: #FFFFFF !important;
                border: 1px solid rgba(0, 0, 0, 0.08) !important;
                border-radius: 20px !important;
                box-shadow: 0 8px 24px rgba(0, 0, 0, 0.04) !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

            /* Hide default Streamlit chrome */
            #MainMenu, footer, header[data-testid="stHeader"] {
                visibility: hidden;
                height: 0;
            }

            html, body, .stApp {
                font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', 'Inter', 'Segoe UI', sans-serif;
                -webkit-font-smoothing: antialiased;
                -moz-osx-font-smoothing: grayscale;
            }

            /* Preserve Streamlit Material icon fonts (e.g., password eye toggle & button icons) */
            [data-testid="stIconMaterial"],
            .material-symbols-rounded,
            .material-symbols-outlined,
            span[translate="no"],
            div[data-baseweb="input"] button span {
                font-family: 'Material Symbols Rounded' !important;
            }

            .block-container {
                max-width: 1140px !important;
                padding-top: 2rem !important;
                padding-bottom: 3rem !important;
                margin: 0 auto !important;
            }

            h1 {
                font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif !important;
                font-size: clamp(2.2rem, 4vw, 3.25rem) !important;
                font-weight: 700 !important;
                letter-spacing: -0.035em !important;
                line-height: 1.08 !important;
                margin-bottom: 0.25rem !important;
            }

            h2 {
                font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif !important;
                font-size: clamp(1.5rem, 2.5vw, 2rem) !important;
                font-weight: 700 !important;
                letter-spacing: -0.025em !important;
                line-height: 1.15 !important;
                margin-bottom: 0.25rem !important;
            }

            h3, h4 {
                font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif !important;
                font-weight: 600 !important;
                letter-spacing: -0.015em !important;
            }

            p, label, input, textarea {
                font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', sans-serif;
            }

            button [data-testid="stMarkdownContainer"] p {
                margin: 0 !important;
                font-weight: 500 !important;
                line-height: 1.25 !important;
            }

            button[kind="primary"] p,
            button[data-testid="stBaseButton-primary"] p {
                color: #FFFFFF !important;
            }

            button[kind="secondary"] p,
            button[data-testid="stBaseButton-secondary"] p,
            button[kind="tertiary"] p,
            button[data-testid="stBaseButton-tertiary"] p {
                color: #1D1D1F !important;
            }

            hr {
                border-color: rgba(134, 134, 139, 0.2) !important;
                margin: 1.25rem 0 !important;
            }

            /* Primary CTA: Apple Blue Pill */
            button[kind="primary"],
            button[data-testid="stBaseButton-primary"] {
                border-radius: 980px !important;
                background: #0071E3 !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                font-size: 0.95rem !important;
                letter-spacing: -0.01em !important;
                padding: 0.65rem 1.35rem !important;
                border: 1px solid transparent !important;
                box-shadow: 0 2px 10px rgba(0, 113, 227, 0.22) !important;
                transition: background-color 0.2s ease, transform 0.2s cubic-bezier(0.25, 1, 0.5, 1), box-shadow 0.2s ease !important;
            }

            button[kind="primary"]:hover,
            button[data-testid="stBaseButton-primary"]:hover {
                background: #0077ED !important;
                transform: translateY(-1px) !important;
                box-shadow: 0 6px 18px rgba(0, 113, 227, 0.32) !important;
            }

            /* Secondary CTA: Frosted Neutral Pill */
            button[kind="secondary"],
            button[data-testid="stBaseButton-secondary"] {
                border-radius: 980px !important;
                background: #E8E8ED !important;
                color: #1D1D1F !important;
                font-weight: 500 !important;
                font-size: 0.95rem !important;
                letter-spacing: -0.01em !important;
                padding: 0.65rem 1.35rem !important;
                border: 1px solid rgba(0, 0, 0, 0.06) !important;
                transition: background-color 0.2s ease, transform 0.2s cubic-bezier(0.25, 1, 0.5, 1) !important;
            }

            button[kind="secondary"]:hover,
            button[data-testid="stBaseButton-secondary"]:hover {
                background: #DCDCE2 !important;
                transform: translateY(-1px) !important;
            }

            /* Tertiary CTA: Clean Apple Obsidian / Ghost Pill */
            button[kind="tertiary"],
            button[data-testid="stBaseButton-tertiary"] {
                border-radius: 980px !important;
                background: #FFFFFF !important;
                color: #1D1D1F !important;
                font-weight: 500 !important;
                font-size: 0.92rem !important;
                padding: 0.6rem 1.2rem !important;
                border: 1px solid rgba(0, 0, 0, 0.1) !important;
                transition: background-color 0.2s ease, border-color 0.2s ease, transform 0.2s ease !important;
            }

            button[kind="tertiary"]:hover,
            button[data-testid="stBaseButton-tertiary"]:hover {
                background: #F5F5F7 !important;
                border-color: rgba(0, 0, 0, 0.22) !important;
                transform: translateY(-1px) !important;
            }

            button:disabled {
                opacity: 0.45 !important;
                transform: none !important;
                box-shadow: none !important;
            }

            /* Form inputs & Selectboxes */
            div[data-baseweb="input"] > div,
            div[data-baseweb="select"] > div {
                border-radius: 12px !important;
                border: 1px solid rgba(0, 0, 0, 0.12) !important;
                background-color: #FFFFFF !important;
                transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
            }

            div[data-baseweb="input"] > div:focus-within,
            div[data-baseweb="select"] > div:focus-within {
                border-color: #0071E3 !important;
                box-shadow: 0 0 0 3px rgba(0, 113, 227, 0.18) !important;
            }

            /* Camera & Audio Widgets */
            div[data-testid="stCameraInput"] > div,
            div[data-testid="stAudioInput"] > div,
            div[data-testid="stFileUploader"] > section {
                border-radius: 18px !important;
                border: 1px solid rgba(0, 0, 0, 0.08) !important;
                background-color: #FFFFFF !important;
                box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04) !important;
            }

            /* Dataframes & Dialogs */
            div[data-testid="stDataFrame"] {
                border-radius: 16px !important;
                overflow: hidden !important;
                border: 1px solid rgba(0, 0, 0, 0.08) !important;
                background: #FFFFFF !important;
            }

            div[role="dialog"] {
                border-radius: 24px !important;
                border: 1px solid rgba(0, 0, 0, 0.08) !important;
                box-shadow: 0 24px 64px rgba(0, 0, 0, 0.18) !important;
            }
        </style>
    """, unsafe_allow_html=True)
