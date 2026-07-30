import streamlit as st

from app.rag.rag_service import RAGService


def render_chat() -> None:
    st.title("Enterprise Document Intelligence Platform")

    st.caption(
        "Production Enterprise RAG Assistant"
    )

    st.write(
        "Ask questions across enterprise documents using Retrieval-Augmented Generation (RAG)."
    )

    st.divider()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if not st.session_state.messages:
        st.info(
            """
### Welcome to EDIP

Try asking one of these questions:

- What is the vacation policy?
- How many holidays do employees receive?
- What is the sick leave policy?
"""
        )

    # Display previous conversation
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if (
                message["role"] == "assistant"
                and "sources" in message
            ):
                with st.expander("Sources"):

                    for source in message["sources"]:
                        st.markdown(
                            f"📄 **{source.document}** "
                            f"(Page {source.page}, "
                            f"Score {source.score:.3f})"
                        )

    question = st.chat_input("Ask a question...")

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        rag = RAGService()

        with st.spinner("Searching documents..."):
            result = rag.ask(question)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": result.answer,
                "sources": result.sources,
            }
        )

        with st.chat_message("assistant"):

            st.markdown(result.answer)

            col1, col2 = st.columns(2)

            col1.metric("Sources", len(result.sources))
            col2.metric("Status", "Grounded")

            with st.expander("Sources"):

                for source in result.sources:
                    st.markdown(
                        f"📄 **{source.document}** "
                        f"(Page {source.page}, "
                        f"Score {source.score:.3f})"
                    )