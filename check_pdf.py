from ingestion.pdf_loader import load_pdf

pages = load_pdf("uploads/IPL_LangGraph_RAG_Dataset.pdf")

for page in pages:
    if "Kolkata" in page["text"] or "Knight Riders" in page["text"]:
        print("=" * 60)
        print(f"Page: {page['page']}")
        print(page["text"])