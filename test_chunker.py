from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_pages

pages = load_pdf("uploads/IPL_LangGraph_RAG_Dataset.pdf")

chunks = chunk_pages(pages)

print("Total Chunks:", len(chunks))

for chunk in chunks[:5]:
    print("=" * 60)
    print("Page:", chunk["page"])
    print(chunk["text"][:300])