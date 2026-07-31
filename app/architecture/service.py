import streamlit as st

from app.architecture.overview import render_overview


class ArchitectureService:

    def render(self):

        page = st.radio(
            "Architecture Views",
            [
                "Executive Overview",
                "Business Capability",
                "C4 Model",
                "AI Pipeline",
                "Technology Stack",
                "Architecture Decisions",
                "Roadmap",
            ],
            horizontal=True,
        )

        if page == "Executive Overview":
            render_overview()

        elif page == "Business Capability":
            st.info("Coming in Sprint 2")

        elif page == "C4 Model":
            st.info("Coming in Sprint 2")

        elif page == "AI Pipeline":
            st.info("Coming in Sprint 2")

        elif page == "Technology Stack":
            st.info("Coming in Sprint 2")

        elif page == "Architecture Decisions":
            st.info("Coming in Sprint 2")

        elif page == "Roadmap":
            st.info("Coming in Sprint 2")