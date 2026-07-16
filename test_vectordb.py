from app.rag.loader import PDFLoader
from app.rag.splitter import DocumentSplitter
from app.rag.embedding import EmbeddingModel
from app.rag.vectordb import VectorDatabase


print("=" * 60)
print("Loading Documents...")
print("=" * 60)

loader = PDFLoader()
documents = loader.load_documents()

print(f"Documents : {len(documents)}")


print("\n" + "=" * 60)
print("Chunking Documents...")
print("=" * 60)

splitter = DocumentSplitter()
chunks = splitter.split_documents(documents)

print(f"Chunks : {len(chunks)}")


print("\n" + "=" * 60)
print("Creating Embeddings...")
print("=" * 60)

embedding_model = EmbeddingModel()

texts = embedding_model.get_texts(chunks)

embeddings = embedding_model.create_embeddings(texts)

embedded_documents = embedding_model.build_documents(
    chunks,
    embeddings
)

print(f"Embeddings : {len(embedded_documents)}")


print("\n" + "=" * 60)
print("Creating Vector Database...")
print("=" * 60)

db = VectorDatabase()

db.create_index()

db.add_documents(embedded_documents)


print("\n" + "=" * 60)
print("Testing Search...")
print("=" * 60)

query = "Who is the No.1 ODI Team?"

query_embedding = embedding_model.model.encode(
    query,
    convert_to_numpy=True
)

results = db.search(
    query_embedding,
    top_k=5
)

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")

    print("-" * 40)

    print("Source :", result["source"])

    print("Score :", result["score"])

    print("Text :")

    print(result["text"][:300])


print("\n" + "=" * 60)
print("Saving Vector Database...")
print("=" * 60)

db.save()

print("\n" + "=" * 60)
print("Loading Vector Database...")
print("=" * 60)

db.load()

print("\n ALL TESTS PASSED SUCCESSFULLY ")