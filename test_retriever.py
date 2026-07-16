from app.rag.loader import PDFLoader
from app.rag.splitter import DocumentSplitter
from app.rag.embedding import EmbeddingModel
from app.rag.vectordb import VectorDatabase
from app.rag.retriever import Retriever



loader = PDFLoader()
documents = loader.load_documents()


splitter = DocumentSplitter()
chunks = splitter.split_documents(documents)


embedding_model = EmbeddingModel()

texts = embedding_model.get_texts(chunks)

embeddings = embedding_model.create_embeddings(texts)

embedded_documents = embedding_model.build_documents(
    chunks,
    embeddings
)

vector_db = VectorDatabase()

vector_db.create_index()

vector_db.add_documents(embedded_documents)


retriever = Retriever(
    embedding_model,
    vector_db
)


query = "Who is the No.1 ODI Team?"

results = retriever.retrieve(query)

context = retriever.build_context(results)

print("=" * 70)
print("Retrieved Context")
print("=" * 70)

print(context)