
from langchain_community.vectorstores import FAISS


# 1. Create and save FAISS vector database
def create_faiss_db(chunks, embeddings, save_path):

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vector_store.save_local(save_path)

    return vector_store


# 2. Load existing FAISS vector database
def load_faiss_db(save_path, embeddings):

    vector_store = FAISS.load_local(
        folder_path=save_path,
        embeddings=embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


# 3. Add new documents to existing FAISS database
def add_documents_to_faiss(vector_store, chunks, save_path):

    vector_store.add_documents(chunks)

    vector_store.save_local(save_path)

    return vector_store


# 4. Search relevant document chunks
def search_faiss_db(vector_store, query, k=3):

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results
