import streamlit as st

from app.architecture.service import ArchitectureService


def render_architecture():

    st.title("🏗 Enterprise Architecture Explorer")

    st.caption(
        "Enterprise Document Intelligence Platform (EDIP)"
    )

    ArchitectureService().render()