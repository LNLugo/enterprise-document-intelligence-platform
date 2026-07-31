import streamlit as st

from app.documents.service import DocumentationService


def render_markdown(doc: str):
    st.markdown(
        DocumentationService.load(doc),
        unsafe_allow_html=True,
    )