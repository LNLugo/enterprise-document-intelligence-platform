import streamlit as st

from app.rag.rag_service import RAGService
from app.documents.service import DocumentService

def render_chat() -> None:
    st.title("Enterprise Document Intelligence Platform")
    tab_chat, tab_docs, tab_eval = st.tabs(
    [
        "💬 Chat",
        "📚 Documents",
        "📊 Evaluation",
    ]
  )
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
                    
        with tab_docs:

          st.subheader("Indexed Documents")

    service = DocumentService()

    documents = service.list_documents()

    if not documents:
        st.info("No indexed documents.")
    else:

        for doc in documents:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(f"### 📄 {doc.name}")

                    st.caption("Enterprise PDF")

                with col2:

                    if doc.indexed:
                        st.success("Indexed")
                    else:
                        st.warning("Pending")

                c1, c2 = st.columns(2)

                c1.metric("Pages", doc.pages)
                c2.metric("Chunks", doc.chunks)
                
                with tab_eval:

                 st.subheader("Evaluation")

    st.info(
        "Evaluation dashboard coming in Release 0.9."
           )