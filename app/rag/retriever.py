from app.rag.embedding import EmbeddingModel
from app.rag.vectordb import VectorDatabase


class Retriever:

    def __init__(
        self,
        embedding_model: EmbeddingModel,
        vector_db: VectorDatabase
    ):

        self.embedding_model = embedding_model
        self.vector_db = vector_db

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ):

        query_embedding = self.embedding_model.model.encode(
            query,
            convert_to_numpy=True
        )

        results = self.vector_db.search(
            query_embedding,
            top_k
        )

        return results

    def build_context(
        self,
        results
    ):

        context = ""

        for result in results:

            context += (
                f"Source: {result['source']}\n"
                f"{result['text']}\n\n"
            )

        return context