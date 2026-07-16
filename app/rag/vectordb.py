import faiss
import numpy as np
import pickle
import os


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

        print("✅ HNSW Index Created")

    def add_documents(self, documents):

        self.documents = documents

        embeddings = np.array(
            [doc["embedding"] for doc in documents],
            dtype=np.float32
        )

        self.index.add(embeddings)

        print(f"✅ {len(documents)} Documents Added")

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
    index_path="vectorstore/vector.index",
    metadata_path="vectorstore/metadata.pkl"
):
    

        faiss.write_index(
            self.index,
            index_path
        )

        with open(metadata_path, "wb") as file:
            pickle.dump(
                self.documents,
                file
            )

        print("✅ Vector Database Saved")

    def load(
    self,
    index_path="vectorstore/vector.index",
    metadata_path="vectorstore/metadata.pkl"
):
    

        self.index = faiss.read_index(
            index_path
        )

        with open(metadata_path, "rb") as file:
            self.documents = pickle.load(file)

        print("Vector Database Loaded")