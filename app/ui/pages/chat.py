import streamlit as st

from app.rag.rag_service import RAGService


def render_chat() -> None:
    """Enterprise RAG Chat Page"""

    st.title("💬 Enterprise RAG Assistant")
    st.caption("Production Enterprise Document Intelligence Platform")

    st.write(
        "Ask questions across enterprise documents using Retrieval-Augmented Generation (RAG)."
    )

    st.divider()

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Welcome message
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

    # Display conversation history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if (
                message["role"] == "assistant"
                and "sources" in message
            ):

                with st.expander("📚 Sources"):

                    for source in message["sources"]:

                        st.markdown(
                            f"**📄 {source.document}**  \n"
                            f"Page: {source.page}  \n"
                            f"Similarity Score: {source.score:.3f}"
                        )

    # User input
    question = st.chat_input("Ask a question...")

    if question:

        # Display user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        rag = RAGService()

        with st.spinner("Searching enterprise knowledge base..."):
            result = rag.ask(question)

        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": result.answer,
                "sources": result.sources,
            }
        )

        # Display assistant response
        with st.chat_message("assistant"):

            st.markdown(result.answer)

            col1, col2 = st.columns(2)

            col1.metric("Sources", len(result.sources))
            col2.metric("Status", "Grounded")

            with st.expander("📚 Sources", expanded=False):

                for source in result.sources:

                    st.markdown(
                        f"**📄 {source.document}**  \n"
                        f"Page: {source.page}  \n"
                        f"Similarity Score: {source.score:.3f}"
                    )