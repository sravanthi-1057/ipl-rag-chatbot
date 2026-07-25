from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_pages(pages):
    """
    Convert page-wise text into smaller chunks while
    preserving page metadata.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = []

    for page in pages:

        texts = splitter.split_text(page["text"])

        for text in texts:

            chunks.append(
                {
                    "page": page["page"],
                    "source": page["source"],
                    "text": text
                }
            )

    return chunks