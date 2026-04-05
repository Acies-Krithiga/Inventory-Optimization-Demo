import streamlit as st


def apply_base_style():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
            --bg-main: #f4f6fb;
            --bg-panel: #ffffff;
            --bg-soft: #eef1f7;
            --text-main: #1d2433;
            --text-muted: #5a6779;
            --accent: #0f6fde;
            --accent-soft: #dce9fb;
            --border: #d9e0ea;
            --shadow: 0 6px 18px rgba(18, 38, 63, 0.08);
        }

        html, body, [class*="css"] {
            font-family: "Manrope", "Space Grotesk", "Segoe UI", sans-serif;
            color: var(--text-main);
            font-size: 16.5px;
        }

        [data-testid="stAppViewContainer"] {
            background: radial-gradient(1200px 600px at 10% -10%, #e7f0ff 0%, rgba(231, 240, 255, 0) 60%),
                        radial-gradient(900px 500px at 100% 0%, #f6f0ff 0%, rgba(246, 240, 255, 0) 55%),
                        var(--bg-main);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
            color: #eef2ff;
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }
        [data-testid="stSidebar"] * {
            color: #eef2ff;
        }
        [data-testid="stSidebar"] a {
            color: #c7d2fe;
        }

        [data-testid="stHeader"] {
            background: transparent;
            border-bottom: 1px solid rgba(0, 0, 0, 0.05);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1200px;
        }

        h1, h2, h3 {
            font-family: "Space Grotesk", "Manrope", "Segoe UI", sans-serif;
            letter-spacing: -0.02em;
        }
        h1 {
            font-size: 2.4rem;
            font-weight: 700;
            color: var(--text-main);
        }
        /* Streamlit page titles */
        [data-testid="stTitle"] h1, .stTitle h1 {
            font-family: "Space Grotesk", "Manrope", "Segoe UI", sans-serif;
            font-size: 3.2rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            line-height: 1.1;
            margin: 0.2rem 0 0.6rem 0;
        }
        .page-title {
            font-size: 7.2rem;
            font-weight: 900;
            margin: 0.2rem 0 0.6rem 0;
            line-height: 1.1;
            display: block;
            letter-spacing: -0.02em;
        }
        .page-title-wrap {
            overflow: visible;
            width: 100%;
        }
        h2 {
            font-size: 1.6rem;
            font-weight: 600;
        }
        h3 {
            font-size: 1.25rem;
            font-weight: 600;
        }
        p, li, label, span {
            color: var(--text-main);
            font-size: 1rem;
        }

        .stMarkdown .caption {
            color: var(--text-muted);
        }

        .stButton > button {
            background: linear-gradient(135deg, #0f6fde 0%, #155ad2 100%);
            border: none;
            color: white;
            border-radius: 12px;
            padding: 0.5rem 1rem;
            font-weight: 600;
            box-shadow: var(--shadow);
            transition: transform 0.08s ease, box-shadow 0.2s ease;
        }
        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 10px 20px rgba(18, 38, 63, 0.12);
        }
        .stButton > button:disabled {
            background: #9bb7e5;
            box-shadow: none;
        }

        [data-testid="stFileUploader"] section {
            border: 1px dashed #9db4d0;
            background: var(--bg-soft);
            border-radius: 14px;
            padding: 0.5rem 0.75rem;
        }

        [data-testid="stMetric"] {
            background: var(--bg-panel);
            border-radius: 14px;
            padding: 0.75rem 1rem;
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
        }

        [data-testid="stExpander"] {
            background: var(--bg-panel);
            border-radius: 12px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
        }

        .stTextInput input, .stNumberInput input, .stDateInput input, .stTextArea textarea {
            background: var(--bg-panel);
            border-radius: 10px;
            border: 1px solid var(--border);
            padding: 0.55rem 0.75rem;
            box-shadow: none;
        }

        .stSelectbox div[data-baseweb="select"], .stMultiSelect div[data-baseweb="select"] {
            background: var(--bg-panel);
            border-radius: 10px;
            border: 1px solid var(--border);
        }

        .stRadio div[role="radiogroup"] {
            background: var(--bg-panel);
            border-radius: 12px;
            border: 1px solid var(--border);
            padding: 0.4rem 0.6rem;
        }

        .stDataFrame, .stTable {
            background: var(--bg-panel);
            border-radius: 12px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
            padding: 0.25rem;
        }

        /* Avoid boxing every markdown block to reduce visual clutter */

        hr {
            border: none;
            height: 1px;
            background: linear-gradient(90deg, rgba(0,0,0,0), rgba(0,0,0,0.15), rgba(0,0,0,0));
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
