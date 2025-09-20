from sentence_transformers import SentenceTransformer
import numpy as np

# Small, fast model for free hosting
model = SentenceTransformer('sentence-transformers/paraphrase-MiniLM-L6-v2')

def get_embeddings(text_chunks):
    embeddings = model.encode(text_chunks)
    return np.array(embeddings)
