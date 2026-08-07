import os
from pathlib import Path

from app.rag.loader import PDFLoader
from app.rag.splitter import DocumentSplitter
from app.rag.embedding import EmbeddingModel
from app.rag.vectordb import VectorDatabase
from app.rag.retriever import Retriever


BASE_DIR = Path(__file__).resolve().parent.parent.parent
INDEX_PATH = str(BASE_DIR / "vectorstore" / "vector.index")
METADATA_PATH = str(BASE_DIR / "vectorstore" / "metadata.pkl")


class RAGPipeline:

    def __init__(self):

        self.embedding_model = None
        self.vector_db = None
        self.retriever = None

    def initialize(self):

        print("=" * 60)
        print("Initializing RAG Pipeline...")
        print("=" * 60)

        self.embedding_model = EmbeddingModel()

        self.vector_db = VectorDatabase()

        if (
            os.path.exists(INDEX_PATH)
            and
            os.path.exists(METADATA_PATH)
        ):

            print("Loading Existing Vector Database...")

            self.vector_db.load(
                INDEX_PATH,
                METADATA_PATH
            )

        else:

            print("Vector Database Not Found")
            print("Creating New Vector Database...")

            
            loader = PDFLoader()
            documents = loader.load_documents()

    
            splitter = DocumentSplitter()
            chunks = splitter.split_documents(documents)

            
            texts = self.embedding_model.get_texts(chunks)

            embeddings = self.embedding_model.create_embeddings(texts)

            embedded_documents = self.embedding_model.build_documents(
                chunks,
                embeddings
            )

            
            self.vector_db.create_index()

            self.vector_db.add_documents(
                embedded_documents
            )

            self.vector_db.save(
                INDEX_PATH,
                METADATA_PATH
            )

       
        self.retriever = Retriever(
            self.embedding_model,
            self.vector_db
        )

        print("=" * 60)
        print("SportsBot RAG Pipeline Ready")
        print("=" * 60)


rag_pipeline = RAGPipeline()