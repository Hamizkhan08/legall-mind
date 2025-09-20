import PyPDF2
from docx import Document

def load_pdf(file):
    text = ""
    reader = PyPDF2.PdfReader(file)
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def load_docx(file):
    doc = Document(file)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text

def load_txt(file):
    return file.read().decode("utf-8")

def load_file(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        return load_pdf(uploaded_file)
    elif name.endswith(".docx"):
        return load_docx(uploaded_file)
    elif name.endswith(".txt"):
        return load_txt(uploaded_file)
    else:
        return ""
