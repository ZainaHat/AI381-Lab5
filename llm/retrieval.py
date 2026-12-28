"""Small bilingual corpus; rank documents by character TF-IDF similarity."""
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = Path(__file__).parent / "docs"


class Retriever:
    def __init__(self):
        self.docs = [(p.stem, p.read_text(encoding="utf-8").strip()) for p in sorted(DOCS.glob("*.txt"))]
        self.vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))
        self.index = self.vectorizer.fit_transform([body for _, body in self.docs])

    def search(self, question, k=2):
        scores = cosine_similarity(self.vectorizer.transform([question]), self.index)[0]
        ranked = sorted(range(len(scores)), key=lambda i: -scores[i])[:k]
        return [
            {"id": self.docs[i][0], "text": self.docs[i][1], "score": round(float(scores[i]), 4)}
            for i in ranked if scores[i] > 0
        ]
