import streamlit as st


def apply_theme() -> None:
    st.set_page_config(
        page_title="Enterprise Document Intelligence Platform",
        page_icon="📄",
        layout="wide",
    )

    st.markdown(
        """
        <style>
            .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )