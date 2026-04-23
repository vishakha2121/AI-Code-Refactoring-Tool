# Lite version without sentence-transformers
class CodeEmbeddings:
    def __init__(self):
        self.embedding_dim = 384
    
    def generate_embedding(self, code: str):
        # Return dummy embedding
        import hashlib
        hash_val = int(hashlib.md5(code.encode()).hexdigest(), 16)
        import random
        random.seed(hash_val)
        return [random.random() for _ in range(self.embedding_dim)]
    
    def batch_generate(self, code_snippets):
        return [self.generate_embedding(code) for code in code_snippets]
    
    def cosine_similarity(self, emb1, emb2):
        import numpy as np
        vec1 = np.array(emb1)
        vec2 = np.array(emb2)
        if np.linalg.norm(vec1) == 0 or np.linalg.norm(vec2) == 0:
            return 0.0
        return float(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)))