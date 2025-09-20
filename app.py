# import streamlit as st
# from utils.file_loader import load_file
# from utils.text_processor import clean_text, chunk_text
# from utils.embeddings import get_embeddings
# from utils.qa_engine import QASystem
# import pandas as pd

# st.set_page_config(page_title="LegalMind", layout="wide")
# st.title("⚖️ LegalMind – AI Legal Document Analyzer")

# uploaded_file = st.file_uploader("Upload a PDF, DOCX, or TXT file", type=["pdf","docx","txt"])

# if uploaded_file:
#     raw_text = load_file(uploaded_file)
#     clean = clean_text(raw_text)
#     chunks = chunk_text(clean)
#     embeddings = get_embeddings(chunks)
    
#     st.success(f"Document processed! Total chunks: {len(chunks)}")

#     qa_system = QASystem(chunks, embeddings)
    
#     st.subheader("Ask a question about the document:")
#     question = st.text_input("Enter your legal question here")
    
#     if question:
#         answers = qa_system.query(question)
#         for i, (ans, score) in enumerate(answers):
#             st.markdown(f"**Answer {i+1} (confidence: {score:.2f})**")
#             st.write(ans)
import streamlit as st
from utils.file_loader import load_file
from utils.text_processor import clean_text, chunk_text
from utils.embeddings import get_embeddings
from utils.qa_engine import QASystem
import pandas as pd

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="LegalMind",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("⚖️ LegalMind")
st.sidebar.markdown("""
**AI-Powered Legal Document Analyzer**

- Upload PDF, DOCX, or TXT files
- Ask questions about legal text
- Get answers with source snippets and confidence
""")

# -----------------------------
# Main UI
# -----------------------------
st.title("⚖️ LegalMind – AI Legal Document Analyzer")
st.markdown("Upload a legal document and start asking questions about it.")

# File Upload
uploaded_file = st.file_uploader(
    "📄 Upload your legal file (PDF, DOCX, TXT)", 
    type=["pdf","docx","txt"]
)

if uploaded_file:
    with st.spinner("Processing document..."):
        raw_text = load_file(uploaded_file)
        clean = clean_text(raw_text)
        chunks = chunk_text(clean)
        embeddings = get_embeddings(chunks)
    
    st.success(f"✅ Document processed! Total chunks: {len(chunks)}")
    
    qa_system = QASystem(chunks, embeddings)
    
    # Question Input
    st.subheader("💬 Ask a question about the document")
    question = st.text_input("Enter your legal question here")
    
    if question:
        with st.spinner("Fetching answers..."):
            answers = qa_system.query(question)
        
        st.subheader("📑 Answers")
        for i, (ans, score) in enumerate(answers):
            with st.expander(f"Answer {i+1} (Confidence: {score:.2f})"):
                st.write(ans)
                
        # Optional: Show raw text chunks in sidebar
        with st.expander("Show all processed chunks (for reference)"):
            for idx, chunk in enumerate(chunks):
                st.write(f"Chunk {idx+1}: {chunk[:200]}...")  # show first 200 chars

# -----------------------------
# Footer
# -----------------------------
st.markdown("""
---
Developed with ❤️ by LegalMind Team
""")
