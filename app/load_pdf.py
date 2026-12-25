
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent


def load_pdfs(pdf_path=None):

    # If no path is provided, load the default PDF
    if pdf_path is None:
        pdf_path = BASE_DIR / "data" / "ai_ml_sample_notes.pdf"

    pdf_path = Path(pdf_path)

    loader = PyPDFLoader(str(pdf_path))

    documents = loader.load()

    print(f"Loaded PDF: {pdf_path.name}")
    print("Total pages:", len(documents))

    return documents
