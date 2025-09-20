import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class QASystem:
    def __init__(self, chunks, embeddings):
        self.chunks = chunks
        self.embeddings = embeddings

    def query(self, question, top_k=3):
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('sentence-transformers/paraphrase-MiniLM-L6-v2')
        q_emb = model.encode([question])
        sims = cosine_similarity(q_emb, self.embeddings)[0]
        top_indices = sims.argsort()[-top_k:][::-1]
        answers = [(self.chunks[i], sims[i]) for i in top_indices]
        return answers
