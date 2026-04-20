from pathlib import Path
from PyPDF2 import PdfReader
from docx import Document


def extract_from_pdf(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    pages = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text.strip())
    if not pages:
        raise ValueError("Could not extract text from PDF.")
    return "\n\n".join(pages)


def extract_from_docx(uploaded_file) -> str:
    doc = Document(uploaded_file)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    if not paragraphs:
        raise ValueError("Could not extract text from DOCX.")
    return "\n\n".join(paragraphs)


def extract_text(uploaded_file, filename: str) -> str:
    ext = Path(filename).suffix.lower()
    if ext == ".pdf":
        return extract_from_pdf(uploaded_file)
    elif ext in (".docx", ".doc"):
        return extract_from_docx(uploaded_file)
    else:
        raise ValueError(f"Unsupported file format: {ext}")
