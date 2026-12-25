# 🧠 SmartDoc-Assistant

### AI-Powered PDF Question Answering using Retrieval-Augmented Generation (RAG)

SmartDoc-Assistant is an AI-powered document assistant that allows users to upload PDF documents and interact with their content through natural language questions.

Built using Python, Streamlit, LangChain, Cohere, and FAISS, the application retrieves relevant information from uploaded documents and generates context-aware answers using a Large Language Model (LLM).

## 🚀 Live Application

**Try SmartDoc-Assistant:** https://hitesh-kumar-smartdoc-assistant.streamlit.app/

## ✨ Key Features

- **PDF Upload:** Upload PDF documents directly through the application.
- **Intelligent Document Processing:** Extract and process PDF content into manageable text chunks.
- **Semantic Search:** Find relevant information using Cohere embeddings and FAISS.
- **AI-Powered Question Answering:** Generate contextual responses using Cohere Chat LLM.
- **Source References:** View source filenames, page numbers, and retrieved text.
- **Interactive Chat Interface:** Ask questions about your documents through a conversational interface.
- **Vector Database:** Create, save, and retrieve document embeddings using FAISS.
- **Modular Architecture:** Separate components for document processing, embeddings, retrieval, and answer generation.

## 🖥️ Application Preview

_Add screenshots of your Streamlit application here._

## 🏗️ Architecture

SmartDoc-Assistant follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Processing

PDF Upload → Text Extraction → Text Chunking → Embedding Generation → FAISS Vector Database

### Question Answering

User Question → Semantic Search → Relevant Context Retrieval → Cohere LLM → AI-Generated Answer

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Streamlit | User interface |
| LangChain | RAG pipeline orchestration |
| Cohere | Embeddings and LLM |
| FAISS | Vector database |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment configuration |

## 📂 Project Structure

```text
SmartDoc-Assistant/
│
├── app/
│   ├── load_pdf.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── faiss_db.py
│   ├── llm.py
│   └── rag_chain.py
│
├── data/
├── .gitignore
├── requirements.txt
├── main.py
├── streamlit_app.py
└── README.md
```

## ⚙️ Run Locally

**Prerequisites:** Python and a Cohere API key.

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure your `COHERE_API_KEY` in a `.env` file.
5. Start the application:

```bash
streamlit run streamlit_app.py
```

## 🔐 Security

- API keys are managed through environment variables or Streamlit Secrets.
- Sensitive configuration files are excluded from Git.
- Uploaded documents and local vector databases are excluded from the public repository.

## 🔮 Future Enhancements

- Support for up to five PDF documents.
- Document deletion and management.
- Duplicate document detection.
- Improved conversation history.
- Persistent cloud storage.

## 👨‍💻 About

SmartDoc-Assistant is a practical implementation of Retrieval-Augmented Generation, demonstrating how Large Language Models can interact with external document knowledge to deliver context-aware answers.

**Built with Python, LangChain, Cohere, FAISS, and Streamlit.**