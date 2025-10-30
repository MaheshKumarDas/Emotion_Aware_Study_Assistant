# basic preprocessing and optional PDF text extraction
import re

def clean_text(text: str) -> str:
    # basic cleaning: remove extra spaces and weird characters
    t = text.replace("\r", " ").replace("\n", " ")
    t = re.sub(r"\s+", " ", t)
    return t.strip()

# Optional: PDF extraction using PyPDF2
def extract_text_from_pdf(uploaded_file) -> str:
    try:
        from PyPDF2 import PdfReader
    except Exception as e:
        return "PyPDF2 not installed. Please paste text instead."

    try:
        reader = PdfReader(uploaded_file)
        out = []
        for p in reader.pages:
            try:
                out.append(p.extract_text() or "")
            except:
                out.append("")
        return "\n".join(out)
    except Exception as e:
        return "Failed to extract text from PDF. Please paste text instead."
