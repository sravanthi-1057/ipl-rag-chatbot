import fitz
import os

def load_pdf(pdf_path: str):
    """
    Extract text from each page of a PDF.

    Returns:
        List of dictionaries:
        [
            {
                "page": 1,
                "text": "...page text..."
            }
        ]
    """

    document = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document):

        text = page.get_text()

        pages.append(
            {
                "page": page_number + 1,
                "text": text,
                "source": os.path.basename(pdf_path)

            }
        )

    document.close()

    return pages