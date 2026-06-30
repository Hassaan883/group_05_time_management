from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load model ONCE (important)
model = SentenceTransformer('all-MiniLM-L6-v2')


class SimpleRAG:
    def __init__(self, corpus_path):
        self.corpus_path = corpus_path
        self.chunks = []
        self.chunk_ids = []
        self.index = None
        self.embeddings = None

        self.load_corpus()
        self.build_index()

    def load_corpus(self):
        with open(self.corpus_path, "r", encoding="utf-8") as f:
            text = f.read()

        self.chunks = [c.strip() for c in text.split("\n") if c.strip()]

        self.chunk_ids = [
            f"G05_C{i+1:03d}" for i in range(len(self.chunks))
        ]

    def build_index(self):
        # only build once per object
        if self.index is None:

            self.embeddings = model.encode(self.chunks)

            self.embeddings = np.array(
                self.embeddings
            ).astype("float32")

            dim = self.embeddings.shape[1]

            self.index = faiss.IndexFlatL2(dim)

            self.index.add(self.embeddings)

    def search(self, query, top_k=3):

        query_vec = model.encode(
            [query]
        ).astype("float32")

        distances, indices = self.index.search(
            query_vec,
            top_k
        )

        results = [self.chunks[i] for i in indices[0]]
        ids = [self.chunk_ids[i] for i in indices[0]]

        return results, ids