import streamlit as st
from document_loader import load_documents, split_documents
from vector_store import create_vector_store
from rag_chatbot import RAGChatbot

st.set_page_config(
    page_title="IntelliDocs AI",
    page_icon="📚"
)

st.title("📚 IntelliDocs AI")
st.caption("Document Intelligence Assistant | L2-01")

st.sidebar.header("Document Assistant")
st.sidebar.info("Ask questions about the company policy.")

if "rag" not in st.session_state:
    with st.spinner("Loading documents and creating vector store..."):
        documents = load_documents()
        chunks = split_documents(documents)
        vector_store = create_vector_store(chunks)
        st.session_state.rag = RAGChatbot(vector_store)

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if question := st.chat_input("Ask about your documents..."):
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching documents..."):
                answer, sources = st.session_state.rag.ask(question)

            response = answer + "\n\n**Retrieved sources:**\n"

            for source in sources:
                response += f"- {source}\n"

            st.markdown(response)

            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )

        except Exception:
            st.error("Unable to process your question.")