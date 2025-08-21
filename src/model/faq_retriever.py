from typing import List, Dict, Any
import joblib, pickle
import numpy as np
from scipy.sparse import csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQRetriever:
    def __init__(self, vectorizer_path: str, matrix_path: str, rows_path: str):
        self.vectorizer: TfidfVectorizer = joblib.load(vectorizer_path)
        self.matrix: csr_matrix = joblib.load(matrix_path)
        with open(rows_path, "rb") as f:
            self.rows: List[Dict[str, Any]] = pickle.load(f)

    def search(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        qv = self.vectorizer.transform([query])
        sims = cosine_similarity(qv, self.matrix)[0]
        idxs = np.argsort(-sims)[:k]
        results = []
        for i in idxs:
            row = dict(self.rows[i])
            row["_score"] = float(sims[i])
            results.append(row)
        return results
        