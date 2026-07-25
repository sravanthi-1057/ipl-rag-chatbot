from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore
from langchain_huggingface import HuggingFaceEmbeddings


class Indexer:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )

        self.collection_name = "ipl_documents"

    def index_chunks(self, chunks):

        documents = []

        for chunk in chunks:

            documents.append(
                Document(
                    page_content=chunk["text"],
                    metadata={
                        "page": chunk["page"],
                        "source": chunk["source"]
                    }
                )
            )

        QdrantVectorStore.from_documents(
            documents=documents,
            embedding=self.embeddings,
            path="qdrant_db",
            collection_name=self.collection_name
        )

        print(f"Indexed {len(documents)} chunks successfully.")