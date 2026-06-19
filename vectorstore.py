import numpy as np

class SimpleVectorDB:

    def __init__(self):
        self.data = []

    def add(self, chunk, embedding):
        self.data.append({
            "chunk": chunk,
            "embedding": embedding
        })

    def cosine_similarity(self, vec1, vec2):
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        return np.dot(vec1, vec2) / (
            np.linalg.norm(vec1) * np.linalg.norm(vec2)
        )

    def search(self, query_embedding, top_k=3):
        scores = []
        for item in self.data:
            similarity = self.cosine_similarity(
                query_embedding,
                item["embedding"]
            )
            scores.append((similarity, item["chunk"]))
        scores.sort(reverse=True)
        return scores[:top_k]