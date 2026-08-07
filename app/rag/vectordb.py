import faiss
import numpy as np
import pickle
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class VectorDatabase:

    def __init__(
        self,
        dimension=768,
        M=32
    ):

        self.dimension = dimension
        self.M = M

        self.index = None
        self.documents = []

    def create_index(self):

        self.index = faiss.IndexHNSWFlat(
            self.dimension,
            self.M
        )

        self.index.hnsw.efConstruction = 200
        self.index.hnsw.efSearch = 64

        print("HNSW Index Created")

    def add_documents(self, documents):

        if not documents:
            print("Warning: No documents provided to add to vector database.")
            return

        embeddings = np.array(
            [doc["embedding"] for doc in documents],
            dtype=np.float32
        )

        if embeddings.ndim == 1:
            embeddings = embeddings.reshape(len(documents), -1)

        if embeddings.shape[0] == 0:
            print("Warning: Embeddings array is empty. Skipping index addition.")
            return

        self.documents.extend(documents)
        self.index.add(embeddings)

        print(f" {len(documents)} Documents Added")

    def search(
        self,
        query_embedding,
        top_k=5
    ):

        query_embedding = np.array(
            [query_embedding],
            dtype=np.float32
        )

        distances, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for index, distance in zip(indices[0], distances[0]):

            if index == -1:
                continue

            results.append(
                {
                    "source": self.documents[index]["source"],
                    "text": self.documents[index]["text"],
                    "score": float(distance)
                }
            )

        return results

    def save(
        self,
        index_path=None,
        metadata_path=None
    ):
        if index_path is None:
            index_path = str(BASE_DIR / "vectorstore" / "vector.index")
        if metadata_path is None:
            metadata_path = str(BASE_DIR / "vectorstore" / "metadata.pkl")

        os.makedirs(os.path.dirname(index_path), exist_ok=True)

        faiss.write_index(
            self.index,
            index_path
        )

        with open(metadata_path, "wb") as file:
            pickle.dump(
                self.documents,
                file
            )

        print("Vector Database Saved")

    def load(
        self,
        index_path=None,
        metadata_path=None
    ):
        if index_path is None:
            index_path = str(BASE_DIR / "vectorstore" / "vector.index")
        if metadata_path is None:
            metadata_path = str(BASE_DIR / "vectorstore" / "metadata.pkl")

        self.index = faiss.read_index(
            index_path
        )

        with open(metadata_path, "rb") as file:
            self.documents = pickle.load(file)

        print("Vector Database Loaded")