from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_pages
from ingestion.embedder import Embedder

# Load PDF
pages = load_pdf("uploads/IPL_LangGraph_RAG_Dataset.pdf")

# Create chunks
chunks = chunk_pages(pages)

# Extract only the text
texts = [chunk["text"] for chunk in chunks]

# Initialize embedder
embedder = Embedder()

# Generate embeddings
vectors = embedder.embed_documents(texts)

print("Number of chunks:", len(texts))
print("Number of vectors:", len(vectors))
print("Embedding dimension:", len(vectors[0]))