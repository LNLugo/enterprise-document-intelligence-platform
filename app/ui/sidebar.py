import streamlit as st
from app.documents.service import DocumentService

APP_VERSION = "v0.8.0-alpha"


def render_sidebar() -> str:

    with st.sidebar:

        page = st.radio(
            "Navigation",
            [
                "🏠 Home",
                "💬 Chat",
                "📄 Documents",
                "📊 Evaluation",
                "🏗 Architecture",
                "🗺 Roadmap",
            ],
            label_visibility="collapsed",
        )

        st.divider()

        service = DocumentService()
        documents = service.list_documents()

        st.title("📄 EDIP")
        st.caption("Enterprise Document Intelligence Platform")

        st.divider()

        st.subheader("System")

        col1, col2 = st.columns(2)

        col1.metric("Status", "🟢 Ready")
        col2.metric("Version", APP_VERSION)

        st.divider()

        st.subheader("Knowledge Base")

        st.metric(
            "Indexed Documents",
            len(documents),
            help="Number of indexed enterprise documents.",
        )

        st.metric(
            "Evaluation",
            "100%",
            help="Latest evaluation run.",
        )

        st.divider()

        st.subheader("Actions")

        if st.button("🗑 Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    return page