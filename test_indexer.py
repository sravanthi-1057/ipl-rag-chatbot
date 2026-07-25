from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_pages
from vectorstore.indexer import Indexer

pages = load_pdf("uploads/IPL_LangGraph_RAG_Dataset.pdf")

chunks = chunk_pages(pages)

indexer = Indexer()

indexer.index_chunks(chunks)