import re
import nltk
nltk.download('punkt')
from nltk.tokenize import sent_tokenize

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)  # Remove multiple spaces/newlines
    text = text.strip()
    return text

def chunk_text(text, chunk_size=500):
    sentences = sent_tokenize(text)
    chunks = []
    chunk = ""
    for sent in sentences:
        if len(chunk) + len(sent) <= chunk_size:
            chunk += " " + sent
        else:
            chunks.append(chunk.strip())
            chunk = sent
    if chunk:
        chunks.append(chunk.strip())
    return chunks
