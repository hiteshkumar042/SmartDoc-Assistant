
from pathlib import Path

# Import existing modules
from app.load_pdf import load_pdfs
from app.text_splitter import split_documents
from app.embeddings import create_embeddings
from app.faiss_db import create_faiss_db, load_faiss_db
from app.llm import create_llm
from app.rag_chain import create_rag_chain, get_answer


# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# FAISS database location
FAISS_PATH = BASE_DIR / "vector_store" / "faiss_index"


def main():

    print("\n===== PDF RAG APPLICATION =====")

    # STEP 1: Load PDF
    print("\nLoading PDF...")
    documents = load_pdfs()

    # STEP 2: Split PDF into chunks
    print("\nSplitting PDF...")
    chunks = split_documents(documents)

    # STEP 3: Initialize Cohere embeddings
    print("\nInitializing Cohere embeddings...")
    embeddings = create_embeddings()

    # STEP 4: Create or load FAISS database
    if FAISS_PATH.exists():

        print("\nLoading existing FAISS database...")

        vector_store = load_faiss_db(
            str(FAISS_PATH),
            embeddings
        )

    else:

        print("\nCreating FAISS database...")

        vector_store = create_faiss_db(
            chunks,
            embeddings,
            str(FAISS_PATH)
        )

    print("\nFAISS database ready!")

    # STEP 5: Initialize Cohere Chat Model
    print("\nInitializing Cohere Chat Model...")
    llm = create_llm()

    # STEP 6: Create RAG Chain
    print("\nCreating RAG Chain...")
    rag_chain = create_rag_chain(llm)

    print("\n===== RAG APPLICATION READY =====")

    # STEP 7: Ask user a question
    question = input("\nAsk a question about your PDF: ")

    # STEP 8: Retrieve context and generate answer
    answer = get_answer(
        rag_chain,
        vector_store,
        question
    )

    # STEP 9: Display final answer
    print("\n===== ANSWER =====")
    print(answer)


if __name__ == "__main__":
    main()
