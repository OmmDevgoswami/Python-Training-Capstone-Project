import streamlit as st
from pathlib import Path
GRAPH_PATH = Path(__file__).resolve().parent / "static" / "graphs"


def load_css():
    st.markdown("""
    <style>
        h1, h2, h3 {
            font-family: 'SpaceGroteskHeader', sans-serif;
            color: #333026;
        }

        p, label {
            font-family: 'SpaceGrotesk', sans-serif;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        section[data-testid="stSidebar"] {
            border-right: 1px solid #c8c6bd;
        }

        div[data-testid="stMetric"] {
            background: rgba(255, 255, 255, 0.35);
            border: 1px solid #c8c6bd;
            padding: 18px;
            border-radius: 12px;
        }

        div[data-testid="stMetricLabel"] {
            color: #777266;
        }

        div[data-testid="stMetricValue"] {
            font-family: 'SpaceGroteskHeader', sans-serif;
            color: #333026;
        }

        .insight-card {
            background: rgba(255, 255, 255, 0.38);
            border-left: 4px solid #bb5a38;
            border-radius: 8px;
            padding: 15px 18px;
            margin: 12px 0;
        }

        .insight-title {
            font-family: 'SpaceGroteskHeader', sans-serif;
            font-size: 17px;
            color: #333026;
            margin-bottom: 5px;
        }

        .insight-text {
            font-size: 14px;
            color: #625f55;
            line-height: 1.6;
        }

        .eyebrow {
            font-family: 'SpaceMono', monospace;
            font-size: 11px;
            letter-spacing: 1px;
            color: #bb5a38;
            text-transform: uppercase;
        }

        div[data-testid="stTabs"] button {
            font-family: 'SpaceGrotesk', sans-serif;
        }

    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle):

    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div class="eyebrow">CHICAGO CRIME ANALYTICS</div>
            <h1 style="font-size: 34px; margin: 5px 0;">
                {title}
            </h1>
            <p style="color: #777266; font-size: 15px;">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_graph(filename, caption=None):
    image_path = GRAPH_PATH / filename
    if image_path.exists():
        st.image(
            str(image_path),
            use_container_width=True
        )
        if caption:
            st.caption(caption)

    else:
        st.error(f"Graph not found: {filename}")
        st.caption(f"Expected location: {image_path}")


def insight_card(title, message):
    st.markdown(
        f"""
        <div class="insight-card">
            <div class="insight-title">{title}</div>
            <div class="insight-text">{message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_header(title, description=None):
    st.markdown(f"### {title}")
    if description:
        st.caption(description)