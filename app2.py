import streamlit as st
from src.rag import EnterpriseRAG

st.set_page_config(
    page_title="Enterprise RAG",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Enterprise RAG")

@st.cache_resource
def load_rag():

    rag = EnterpriseRAG()
    rag.load()

    return rag

rag = load_rag()

question = st.text_input(
    "Ask a question"
)

if st.button("Search"):

    with st.spinner("Thinking..."):

        result = rag.ask(question)

    st.subheader("Answer")

    st.write(result["answer"])
