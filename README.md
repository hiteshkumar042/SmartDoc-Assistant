PDF RAG ASSISTANT
=================

Project Overview
----------------
PDF RAG Assistant is a Python application that lets users ask questions about
information contained in PDF documents. It uses Retrieval-Augmented Generation
(RAG): the application searches the PDF content for relevant passages and sends
those passages to a Cohere language model to generate an answer.

The project currently uses one sample PDF:
    data/ai_ml_sample_notes.pdf

The planned version will support exactly five PDF documents.

Technologies and Packages
-------------------------

1. Python
   The main programming language used to build the application and connect
   the different components.

2. LangChain
   Helps connect document processing, embeddings, the vector database, the
   language model, and the RAG question-answering workflow.

3. langchain-community
   Provides community integrations, including the FAISS vector-store
   integration and document-loading integrations used by LangChain.

4. langchain-cohere
   Provides the Cohere integrations used for text embeddings and the chat
   language model.

5. langchain-text-splitters
   Splits long PDF text into smaller, overlapping chunks so that relevant
   sections can be retrieved efficiently.

6. Cohere Embeddings (embed-english-v3.0)
   Converts text chunks and user questions into numerical vectors. These
   vectors represent semantic meaning and allow similarity-based retrieval.

7. Cohere Chat LLM (ChatCohere)
   Receives the question and retrieved PDF context and generates a
   natural-language answer.

8. FAISS (faiss-cpu)
   Stores and searches embedding vectors. It finds document chunks that are
   semantically similar to the user's question.

9. pypdf
   Supports reading and extracting text from PDF files through the PDF
   loading integration.

10. python-dotenv
    Loads environment variables, such as the Cohere API key, from the .env
    file.

11. Streamlit
    Provides the web interface, including the question input, Ask button,
    answer display, loading indicator, and retrieved-source display.

12. pathlib (Python standard library)
    Builds project paths in a way that works reliably on Windows.

Project Structure
-----------------

RAG App/
|
|-- app/
|   |-- __init__.py
|   |-- load_pdf.py
|   |-- text_splitter.py
|   |-- embeddings.py
|   |-- faiss_db.py
|   |-- llm.py
|   |-- rag_chain.py
|
|-- data/
|   |-- ai_ml_sample_notes.pdf
|
|-- vector_store/
|   |-- faiss_index/
|
|-- .venv/
|-- .env
|-- requirements.txt
|-- main.py
|-- streamlit_app.py
|-- README.txt


What Each Project File Does
---------------------------

app/load_pdf.py
    Loads PDF files and returns their content as document objects. Document
    metadata can include the source file and page number.

app/text_splitter.py
    Splits loaded PDF documents into smaller chunks using
    RecursiveCharacterTextSplitter. The current settings are:
        chunk_size = 1000
        chunk_overlap = 200

    Chunking keeps the text manageable for embedding and retrieval. Overlap
    helps preserve context between neighboring chunks.

app/embeddings.py
    Creates the Cohere embedding model using embed-english-v3.0. The model
    converts text into vectors for semantic search.

app/faiss_db.py
    Creates the FAISS vector database from document chunks and their
    embeddings, saves it to disk, loads an existing database, and supports
    similarity searches.

app/llm.py
    Creates and configures the Cohere chat language model through ChatCohere.

app/rag_chain.py
    Builds the RAG prompt and chain. It combines retrieved document context
    with the user's question, sends them to the language model, and returns
    the generated answer.

main.py
    Runs the terminal-based version of the application. It connects the
    modules and accepts questions through the terminal.

streamlit_app.py
    Runs the web-based version of the application. It initializes the RAG
    components, accepts a question through Streamlit, displays the answer,
    and shows retrieved document chunks with source and page information.

.env
    Stores private configuration values such as the Cohere API key.
    Do not commit this file to a public Git repository.

requirements.txt
    Lists the Python packages required by the project.


How the RAG Application Works
-----------------------------

The application follows two main phases:

A. Document Ingestion and FAISS Index Creation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Read the PDF
   The PDF loader reads the selected PDF and extracts its text page by page.

2. Split the text
   The text splitter divides the extracted text into chunks of approximately
   1,000 characters, with 200 characters of overlap.

3. Generate embeddings
   The Cohere embedding model converts each text chunk into a numerical vector.

4. Create the FAISS database
   FAISS stores the vectors along with their associated document chunks and
   metadata.

5. Save the database
   The FAISS index is saved under:
       vector_store/faiss_index/

   The saved index can be loaded later, avoiding the need to recreate it
   every time the application starts.

B. Question Answering
~~~~~~~~~~~~~~~~~~~~~

1. The user enters a question in the terminal or Streamlit interface.

2. The question is converted into an embedding using the same Cohere
   embedding model.

3. FAISS performs a similarity search to find document chunks whose vectors
   are closest to the question vector.

4. The RAG chain combines the user's question with the retrieved PDF context.

5. The Cohere chat model receives the prompt and generates an answer based
   on the supplied context.

6. The application displays the answer.

7. The Streamlit interface also performs a source search and displays
   retrieved chunks, their PDF filenames, and page numbers when available.

Important:
The source display in the current Streamlit implementation performs a
separate similarity search from the search used inside answer generation.
For exact source-to-answer matching, the RAG workflow can later be updated
to return both the answer and the documents used to generate it.


How to Set Up the Project on Windows
------------------------------------

1. Open the project folder in VS Code.

2. Create a virtual environment if one does not already exist:
       python -m venv .venv

3. Activate the virtual environment in PowerShell:
       .venv\Scripts\Activate.ps1

4. Install the dependencies:
       pip install -r requirements.txt

5. Add your Cohere API key to the .env file using the variable name expected
   by your application. For example:
       COHERE_API_KEY=your_cohere_api_key

   Keep the real API key private. Do not share it in screenshots or commit
   it to source control.

6. Make sure the PDF is available in the data folder.

7. Build the FAISS index if it has not already been created, using the
   ingestion workflow in the project.


How to Run the Application
---------------------------

Terminal version:
    python main.py

Streamlit web version:
    streamlit run streamlit_app.py

After starting Streamlit, open the local URL shown in the terminal. Streamlit
normally opens the application in your default web browser.


Current Project Status
----------------------

The terminal-based RAG application is working. It can load the sample PDF,
split its text, generate Cohere embeddings, create and save a FAISS database,
load the saved database, retrieve relevant chunks, and generate answers
through the Cohere chat model.

The Streamlit interface is being added on top of the existing RAG modules.
The current interface includes a sidebar, question form, answer display,
and a retrieved-sources section.

Planned improvement:
    Support exactly five PDF documents and make the displayed sources match
    the exact documents used to generate each answer.


Security and Maintenance Notes
------------------------------

- Never publish the Cohere API key.
- Keep .env out of public Git repositories.
- Keep the virtual environment (.venv) out of source control.
- Keep the FAISS index files available if you want to reuse the saved index.
- Rebuild the FAISS index after changing the source PDFs or chunking settings.
- Ensure the same embedding model and compatible settings are used when
  creating and loading the FAISS database.
