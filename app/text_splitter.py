
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    # Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    # Split documents into smaller chunks
    chunks = text_splitter.split_documents(documents)

    print("Total chunks:", len(chunks))

    return chunks
