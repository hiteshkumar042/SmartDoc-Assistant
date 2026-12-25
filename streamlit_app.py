
import streamlit as st
from pathlib import Path

from app.load_pdf import load_pdfs
from app.text_splitter import split_documents
from app.embeddings import create_embeddings
from app.faiss_db import (
    load_faiss_db,
    create_faiss_db,
    add_documents_to_faiss
)
from app.llm import create_llm
from app.rag_chain import create_rag_chain, get_answer


# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data" / "uploads"

FAISS_PATH = BASE_DIR / "vector_store" / "faiss_index"

st.set_page_config(
    page_title="SmartDoc-Assistant",
    page_icon="✨",
    layout="centered"
)


# --------------------------------------------------
# 2. CSS Styling
# --------------------------------------------------

st.markdown("""
<style>

.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

.main-title {
    text-align: center;
    font-size: 30px;
    font-weight: 700;
}

.subtitle {
    text-align: center;
    color: #888888;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. Header
# --------------------------------------------------

st.markdown(
    '<div class="main-title">✨ SmartDoc-Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions about your PDF documents</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# 4. Initialize RAG Components
# --------------------------------------------------

@st.cache_resource
def initialize_rag():

    embeddings = create_embeddings()

    llm = create_llm()

    rag_chain = create_rag_chain(llm)

    return embeddings, llm, rag_chain


try:

    embeddings, llm, rag_chain = initialize_rag()

except Exception as e:

    st.error(f"Unable to initialize RAG: {e}")
    st.stop()


# --------------------------------------------------
# 5. Load FAISS Database
# --------------------------------------------------

if "vector_store" not in st.session_state:

    if FAISS_PATH.exists():

        try:

            st.session_state.vector_store = load_faiss_db(
                str(FAISS_PATH),
                embeddings
            )

        except Exception as e:

            st.error(f"Unable to load FAISS database: {e}")
            st.stop()

    else:

        st.session_state.vector_store = None


# --------------------------------------------------
# 6. PDF Upload Section
# --------------------------------------------------

st.sidebar.header("📄 Upload PDF")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)


if uploaded_file is not None:

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    file_path = DATA_DIR / uploaded_file.name

    # Process each uploaded file only once per session
    if st.session_state.get("processed_file") != uploaded_file.name:

        try:

            # Save uploaded PDF
            with open(file_path, "wb") as file:

                file.write(uploaded_file.getbuffer())

            # Load PDF
            with st.spinner("Loading PDF..."):

                documents = load_pdfs(file_path)

            # Split PDF
            with st.spinner("Splitting PDF into chunks..."):

                chunks = split_documents(documents)

            # Create or update FAISS
            with st.spinner("Creating embeddings and updating FAISS..."):

                if st.session_state.vector_store is None:

                    vector_store = create_faiss_db(
                        chunks,
                        embeddings,
                        str(FAISS_PATH)
                    )

                else:

                    vector_store = add_documents_to_faiss(
                        st.session_state.vector_store,
                        chunks,
                        str(FAISS_PATH)
                    )

            st.session_state.vector_store = vector_store

            st.session_state.processed_file = uploaded_file.name

            st.sidebar.success(
                f"Successfully processed: {uploaded_file.name}"
            )

        except Exception as e:

            st.sidebar.error(f"PDF processing failed: {e}")


# --------------------------------------------------
# 7. Chat History
# --------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# 8. Chat Input
# --------------------------------------------------

question = st.chat_input(
    "Ask a question about your PDF..."
)


# --------------------------------------------------
# 9. Process User Question
# --------------------------------------------------

if question:

    if st.session_state.vector_store is None:

        st.warning("Please upload a PDF before asking questions.")

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching PDF and generating answer..."):

                try:

                    answer, sources = get_answer(
                        rag_chain,
                        st.session_state.vector_store,
                        question
                    )

                    st.markdown(answer)

                    # Display retrieved sources
                    with st.expander("📚 View Retrieved Sources"):

                        for index, source in enumerate(sources, start=1):

                            filename = Path(
                                source.metadata.get("source", "Unknown")
                            ).name

                            page = source.metadata.get("page", 0) + 1

                            st.markdown(
                                f"**Source {index}: {filename}**"
                            )

                            st.write(f"Page: {page}")

                            st.write(source.page_content)

                            st.divider()

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    st.error(f"Something went wrong: {e}")
