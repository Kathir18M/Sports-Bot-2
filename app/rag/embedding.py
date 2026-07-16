from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(
        self,
        model_name="BAAI/bge-base-en-v1.5"
    ):

        self.model = SentenceTransformer(model_name)


    def get_texts(self, chunks):

        return [
            chunk["text"]
            for chunk in chunks
        ]


    def create_embeddings(
        self,
        texts
    ):

        embeddings = self.model.encode(

            texts,

            batch_size=32,

            show_progress_bar=True,

            convert_to_numpy=True

        )

        return embeddings


    def build_documents(
        self,
        chunks,
        embeddings
    ):

        documents = []

        for chunk, embedding in zip(chunks, embeddings):

            documents.append(

                {

                    "source": chunk["source"],

                    "text": chunk["text"],

                    "embedding": embedding

                }

            )

        return documents