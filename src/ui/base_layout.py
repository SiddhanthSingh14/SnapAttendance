import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            /* Edge-to-edge dark canvas — hide default white Streamlit top bar */
            header[data-testid="stHeader"],
            div[data-testid="stToolbar"],
            div[data-testid="stDecoration"] {
                display: none !important;
                background: transparent !important;
            }

            .stApp {
                background-color: #0F172A !important;
                background-image:
                    radial-gradient(ellipse 68% 42% at 50% -6%, rgba(45, 212, 191, 0.09) 0%, rgba(15, 23, 42, 0) 68%),
                    radial-gradient(rgba(148, 163, 184, 0.14) 1px, transparent 1px) !important;
                background-size: 100% 100%, 24px 24px !important;
                background-position: top center, 0 0 !important;
                background-repeat: no-repeat, repeat !important;
                color: #F8FAFC;
            }

            .stApp .block-container {
                max-width: 960px;
                padding-top: 2.75rem !important;
                padding-bottom: 2.25rem !important;
            }

            /* Portal cards */
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
                background-color: #FFFFFF !important;
                border: 1px solid #E2E8F0 !important;
                border-top: 3px solid #0F766E !important;
                border-radius: 16px !important;
                padding: 1.85rem 1.85rem 1.65rem 1.85rem !important;
                box-shadow: 0 22px 44px -20px rgba(2, 6, 23, 0.60), 0 1px 3px rgba(15, 23, 42, 0.08) !important;
                transition: all 0.2s ease !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:nth-of-type(2) {
                border-top: 3px solid #334155 !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:hover {
                transform: translateY(-3px);
                box-shadow: 0 28px 56px -22px rgba(2, 6, 23, 0.72), 0 4px 12px rgba(15, 23, 42, 0.10) !important;
            }

            /* Scoped card typography (excludes button text!) */
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] h2,
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] h3 {
                color: #0F172A !important;
                font-size: 1.45rem !important;
                font-weight: 700 !important;
                letter-spacing: -0.025em !important;
                margin: 0 !important;
                padding: 0 !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] p.snap-portal-desc {
                color: #475569 !important;
                font-size: 0.92rem !important;
                line-height: 1.5 !important;
                margin: 0.4rem 0 1rem 0 !important;
            }

            .snap-card-top {
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 1rem;
            }

            .snap-role-tag {
                font-family: 'Inter', sans-serif !important;
                font-size: 0.70rem !important;
                font-weight: 700 !important;
                letter-spacing: 0.08em !important;
                text-transform: uppercase !important;
                padding: 4px 9px;
                border-radius: 999px;
            }

            .snap-role-student {
                color: #0F766E !important;
                background: #F0FDFA;
                border: 1px solid #CCFBF1;
            }

            .snap-role-teacher {
                color: #334155 !important;
                background: #F1F5F9;
                border: 1px solid #E2E8F0;
            }

            .snap-check-list {
                list-style: none;
                padding: 0;
                margin: 0 0 1.35rem 0;
                display: flex;
                flex-direction: column;
                gap: 0.55rem;
            }

            .snap-check-list li {
                display: flex;
                align-items: center;
                gap: 0.55rem;
                font-family: 'Inter', sans-serif !important;
                font-size: 0.88rem !important;
                font-weight: 500 !important;
                color: #334155 !important;
                line-height: 1.35;
            }

            /* Crisp button text contrast inside Home portal cards */
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[data-testid="stBaseButton-primary"],
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[kind="primary"] {
                background-color: #0F766E !important;
                border-color: #0F766E !important;
                color: #FFFFFF !important;
                font-weight: 600 !important;
                padding: 0.65rem 1.2rem !important;
                border-radius: 10px !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[data-testid="stBaseButton-primary"]:hover,
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[kind="primary"]:hover {
                background-color: #115E59 !important;
                border-color: #115E59 !important;
            }

            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[data-testid="stBaseButton-primary"] p,
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[data-testid="stBaseButton-primary"] span,
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[kind="primary"] p,
            .stApp div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] button[kind="primary"] span {
                color: #FFFFFF !important;
                font-weight: 600 !important;
            }

            /* Compact 3-step strip below cards */
            .snap-steps-wrap {
                margin-top: 2rem;
                padding-top: 1.5rem;
                border-top: 1px solid rgba(148, 163, 184, 0.14);
            }

            .snap-steps-grid {
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 1.15rem;
            }

            .snap-step {
                background: rgba(30, 41, 59, 0.55);
                border: 1px solid rgba(148, 163, 184, 0.16);
                border-radius: 12px;
                padding: 1rem 1.1rem;
            }

            .snap-step-title {
                font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
                font-size: 0.90rem !important;
                font-weight: 700 !important;
                color: #F8FAFC !important;
                margin: 0 0 0.3rem 0 !important;
                letter-spacing: -0.01em;
            }

            .snap-step-num {
                color: #5EEAD4 !important;
                font-family: 'JetBrains Mono', monospace !important;
                font-size: 0.80rem !important;
                font-weight: 600 !important;
                margin-right: 0.25rem;
            }

            .snap-step-desc {
                font-family: 'Inter', sans-serif !important;
                font-size: 0.83rem !important;
                color: #94A3B8 !important;
                line-height: 1.45 !important;
                margin: 0 !important;
            }

            @media (max-width: 720px) {
                .snap-steps-grid {
                    grid-template-columns: 1fr;
                }
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background-color: #F8FAFC !important;
                color: #0F172A;
            }

            .stApp .block-container {
                max-width: 1080px;
                padding-top: 2rem !important;
                padding-bottom: 3rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

            html, body, .stApp {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            }

            h1, h2, h3 {
                font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
                letter-spacing: -0.025em !important;
                color: #0F172A;
            }

            h1 {
                font-size: 2.5rem !important;
                font-weight: 800 !important;
                line-height: 1.1 !important;
                margin-bottom: 0.25rem !important;
            }

            h2 {
                font-size: 1.55rem !important;
                font-weight: 700 !important;
                line-height: 1.2 !important;
                margin-bottom: 0.25rem !important;
            }

            h3 {
                font-size: 1.15rem !important;
                font-weight: 600 !important;
            }

            p, label, span {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            }

            hr {
                border-color: #E2E8F0 !important;
                margin: 1.25rem 0 !important;
            }

            /* Action buttons — scoped so dialog close/icon buttons keep native styles */
            button[data-testid="stBaseButton-primary"],
            button[kind="primary"] {
                background-color: #0F766E !important;
                color: #FFFFFF !important;
                border: 1px solid #0F766E !important;
                border-radius: 10px !important;
                font-family: 'Inter', sans-serif !important;
                font-weight: 600 !important;
                font-size: 0.92rem !important;
                padding: 0.55rem 1.15rem !important;
                box-shadow: 0 1px 2px rgba(15, 23, 42, 0.08) !important;
                transition: background-color 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease !important;
            }

            button[data-testid="stBaseButton-primary"]:hover:not(:disabled),
            button[kind="primary"]:hover:not(:disabled) {
                background-color: #115E59 !important;
                border-color: #115E59 !important;
                box-shadow: 0 4px 10px -2px rgba(15, 118, 110, 0.28) !important;
            }

            button[data-testid="stBaseButton-secondary"],
            button[kind="secondary"] {
                background-color: #FFFFFF !important;
                color: #0F172A !important;
                border: 1px solid #CBD5E1 !important;
                border-radius: 10px !important;
                font-family: 'Inter', sans-serif !important;
                font-weight: 500 !important;
                font-size: 0.92rem !important;
                padding: 0.55rem 1.15rem !important;
                box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04) !important;
                transition: background-color 0.15s ease, border-color 0.15s ease !important;
            }

            button[data-testid="stBaseButton-secondary"]:hover:not(:disabled),
            button[kind="secondary"]:hover:not(:disabled) {
                background-color: #F1F5F9 !important;
                border-color: #94A3B8 !important;
            }

            button[data-testid="stBaseButton-tertiary"],
            button[kind="tertiary"] {
                background-color: #F1F5F9 !important;
                color: #334155 !important;
                border: 1px solid #E2E8F0 !important;
                border-radius: 10px !important;
                font-family: 'Inter', sans-serif !important;
                font-weight: 500 !important;
                font-size: 0.92rem !important;
                padding: 0.55rem 1.15rem !important;
                transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease !important;
            }

            button[data-testid="stBaseButton-tertiary"]:hover:not(:disabled),
            button[kind="tertiary"]:hover:not(:disabled) {
                background-color: #E2E8F0 !important;
                border-color: #CBD5E1 !important;
                color: #0F172A !important;
            }

            button[data-testid^="stBaseButton-"]:disabled,
            button[kind="primary"]:disabled,
            button[kind="secondary"]:disabled,
            button[kind="tertiary"]:disabled {
                opacity: 0.45 !important;
                cursor: not-allowed !important;
            }

            /* Inputs, selects, and containers */
            div[data-testid="stTextInput"] input,
            div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
                background-color: #FFFFFF !important;
                border: 1px solid #CBD5E1 !important;
                border-radius: 10px !important;
                color: #0F172A !important;
            }

            div[data-testid="stTextInput"] input:focus {
                border-color: #0F766E !important;
                box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14) !important;
            }

            div[data-testid="stVerticalBlockBorderWrapper"] {
                background-color: #FFFFFF !important;
                border: 1px solid #E2E8F0 !important;
                border-radius: 14px !important;
                padding: 1.5rem !important;
                box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04) !important;
            }

            div[data-testid="stDataFrame"] {
                border: 1px solid #E2E8F0 !important;
                border-radius: 12px !important;
                overflow: hidden;
            }

            div[data-testid="stAlert"] {
                border-radius: 10px !important;
            }

            div[role="dialog"] {
                border-radius: 16px !important;
                border: 1px solid #E2E8F0 !important;
            }
        </style>
    """, unsafe_allow_html=True)
