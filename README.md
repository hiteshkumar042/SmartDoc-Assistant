🧠 SmartDoc-Assistant – Chat with Your Documents

SmartDoc-Assistant is a Python-based PDF Question Answering application built using Retrieval-Augmented Generation (RAG). It allows users to upload PDF documents, ask questions about their content, and receive AI-generated answers based on relevant information retrieved directly from those documents.

The application combines LangChain, Cohere, FAISS, and Streamlit to provide an interactive document question-answering experience.

---

## 🚀 Features

- **PDF Upload:** Upload PDF documents directly through the Streamlit interface.
- **PDF Text Extraction:** Extract text and metadata from PDF documents.
- **Text Chunking:** Split large documents into smaller, overlapping chunks.
- **Semantic Search:** Retrieve relevant document sections using Cohere embeddings and FAISS.
- **AI-Powered Answers:** Generate contextual answers using Cohere Chat LLM.
- **Source References:** Display retrieved PDF filenames, page numbers, and relevant text.
- **Persistent Vector Storage:** Save and load FAISS indexes locally.
- **Interactive Chat Interface:** Ask questions and view responses through Streamlit.
- **Modular Architecture:** Separate modules for document loading, splitting, embeddings, vector storage, and question answering.

**Planned Enhancement:** Support up to exactly five PDF documents with document management functionality.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline orchestration |
| LangChain Community | PDF loading and FAISS integration |
| LangChain Cohere | Cohere embeddings and Chat LLM integration |
| Cohere `embed-english-v3.0` | Text embedding generation |
| Cohere `command-a-03-2025` | AI-powered answer generation |
| FAISS (`faiss-cpu`) | Vector storage and similarity search |
| PyPDF | PDF text extraction |
| Streamlit | Web application interface |
| python-dotenv | Environment variable management |

---

## 📁 Project Structure

```text
DocuMind-AI/
│
├── app/
│   ├── __init__.py
│   ├── load_pdf.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── faiss_db.py
│   ├── llm.py
│   └── rag_chain.py
│
├── data/
│   ├── ai_ml_sample_notes.pdf
│   └── uploads/
│
├── vector_store/
│   └── faiss_index/
│
├── .venv/
├── .env
├── .gitignore
├── requirements.txt
├── main.py
├── streamlit_app.py
└── README.md
```

---

## 🧩 Application Architecture

DocuMind AI follows the Retrieval-Augmented Generation (RAG) architecture.

### 1. Document Ingestion Pipeline

When a PDF is uploaded, the application processes it through the following stages:

1. **PDF Loading:** PyPDFLoader extracts text and page metadata.
2. **Text Splitting:** RecursiveCharacterTextSplitter divides the document into smaller chunks.
3. **Embedding Generation:** Cohere converts text chunks into numerical vector representations.
4. **Vector Storage:** FAISS stores the embeddings and associated document metadata.
5. **Index Persistence:** The FAISS database is saved locally for future use.

### 2. Question Answering Pipeline

When a user asks a question:

1. The question is submitted through the Streamlit chat interface.
2. FAISS performs semantic similarity search.
3. The most relevant document chunks are retrieved.
4. Retrieved context and the question are passed to the RAG prompt.
5. Cohere Chat LLM generates an answer using the supplied context.
6. The application displays the answer along with retrieved source information.

---

## ⚙️ Text Splitting Configuration

The application currently uses `RecursiveCharacterTextSplitter`.

```python
chunk_size = 1000
chunk_overlap = 200
```

- **Chunk Size:** Approximately 1,000 characters per chunk.
- **Chunk Overlap:** 200 characters shared between neighboring chunks.

This helps preserve contextual information while processing large PDF documents.

---

## 🔑 Environment Configuration

Create a `.env` file in the project root directory.

```env
COHERE_API_KEY=your_cohere_api_key
```

Get your API key from:

https://dashboard.cohere.com/api-keys

**Important:** Never commit your `.env` file or expose your API key in a public repository.

---

## 💻 Installation and Setup

### Prerequisites

- Python
- Visual Studio Code
- Git
- Cohere API key

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd DocuMind-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create the `.env` file and add your Cohere API key.

### Step 6: Run the Application

Start the Streamlit application:

```bash
streamlit run streamlit_app.py
```

Open the local URL displayed in the terminal.

---

## ▶️ Running the Application

### Streamlit Web Application

```bash
streamlit run streamlit_app.py
```

The web interface allows users to:

- Upload PDF documents.
- Ask questions about uploaded documents.
- View AI-generated answers.
- Expand retrieved sources to inspect filenames, page numbers, and text chunks.

### Terminal Application

```bash
python main.py
```

The terminal application provides a command-line interface for testing the RAG pipeline.

---

## 📦 FAISS Vector Database

FAISS is used to store document embeddings and perform similarity searches.

The database is stored in:

```text
vector_store/faiss_index/
```

The application supports:

- Creating a FAISS database.
- Saving the database locally.
- Loading an existing database.
- Adding new document chunks to an existing database.
- Retrieving relevant document chunks using similarity search.

---

## 🔒 Security and Configuration

- API credentials are stored in environment variables.
- `.env` is excluded from Git using `.gitignore`.
- Uploaded PDFs and generated vector indexes should not be committed to a public repository.
- FAISS persistence on cloud hosting requires suitable persistent storage if indexes must survive application restarts.

---

## ☁️ Deployment

The application is designed for deployment using **Streamlit Community Cloud**.

Deployment workflow:

1. Push the project to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `streamlit_app.py` as the main application file.
4. Configure `COHERE_API_KEY` through Streamlit secrets.
5. Deploy the application.

Streamlit Community Cloud:

https://share.streamlit.io/

---

## 📌 Current Project Status

| Component | Status |
|---|---|
| PDF Loading | Completed |
| Text Splitting | Completed |
| Cohere Embeddings | Completed |
| FAISS Database Creation | Completed |
| FAISS Database Loading | Completed |
| FAISS Document Updates | Implemented |
| Cohere Chat LLM | Completed |
| RAG Chain | Completed |
| Terminal Application | Working |
| Streamlit Interface | Implemented |
| PDF Upload and Indexing | Implemented; testing required |
| Source and Page Display | Implemented |
| Five-PDF Management | Planned |
| Cloud Deployment | Planned |

---

## 🎯 Future Enhancements

- Support up to five PDF documents.
- Prevent duplicate PDF indexing.
- Add PDF deletion and document management.
- Improve chat history and conversation management.
- Add persistent cloud storage for uploaded PDFs and FAISS indexes.
- Improve error handling and document validation.
- Deploy the application publicly.

---

## 👨‍💻 Project Purpose

This project is built as a hands-on learning experience to understand and implement Retrieval-Augmented Generation using Python, LangChain, Cohere, FAISS, and Streamlit.

It demonstrates how Large Language Models can be combined with external document knowledge to build practical AI-powered applications.

**Built with Python, LangChain, Cohere, FAISS, and Streamlit.**
