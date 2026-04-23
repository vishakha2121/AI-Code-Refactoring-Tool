import sqlite3
import json
from typing import List, Dict, Optional
from app.config import settings

class VectorStore:
    """Store and retrieve code embeddings"""
    
    def __init__(self, db_path: str = "vector_store.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        """Initialize SQLite database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS code_vectors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code_snippet TEXT,
                embedding TEXT,
                metadata TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
    
    def store(self, code: str, embedding: List[float], metadata: Dict = None):
        """Store code with its embedding"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO code_vectors (code_snippet, embedding, metadata)
            VALUES (?, ?, ?)
        """, (code, json.dumps(embedding), json.dumps(metadata or {})))
        conn.commit()
        conn.close()
    
    def search_similar(self, query_embedding: List[float], top_k: int = 5) -> List[Dict]:
        """Find similar code snippets"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT code_snippet, embedding, metadata FROM code_vectors")
        rows = cursor.fetchall()
        conn.close()
        
        from app.services.code_embeddings import CodeEmbeddings
        embedder = CodeEmbeddings()
        
        results = []
        for code, emb_json, meta_json in rows:
            emb = json.loads(emb_json)
            similarity = embedder.cosine_similarity(query_embedding, emb)
            results.append({
                "code": code,
                "similarity": similarity,
                "metadata": json.loads(meta_json)
            })
        
        results.sort(key=lambda x: x["similarity"], reverse=True)
        return results[:top_k]