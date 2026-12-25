
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def create_rag_chain(llm):

    # Define the prompt template
    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful AI assistant.

        Answer the user's question using ONLY the
        provided context.

        If the answer is not available in the context,
        say: "I could not find this information
        in the provided PDF."

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    # Create the RAG chain
    rag_chain = prompt | llm | StrOutputParser()

    return rag_chain


def get_answer(rag_chain, vector_store, question):

    # STEP 1: Retrieve relevant documents from FAISS
    documents = vector_store.similarity_search(
        query=question,
        k=3
    )

    # STEP 2: Combine retrieved document text
    context = "\n\n".join(
        document.page_content for document in documents
    )

    # STEP 3: Generate answer using Cohere LLM
    answer = rag_chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    # STEP 4: Return answer and retrieved documents
    return answer, documents
