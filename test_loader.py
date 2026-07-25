from ingestion.pdf_loader import load_pdf

pdf = "uploads/IPL_LangGraph_RAG_Dataset.pdf"

pages = load_pdf(pdf)

for page in pages:

    print("=" * 60)

    print("Page:", page["page"])

    print(page["text"][:500])