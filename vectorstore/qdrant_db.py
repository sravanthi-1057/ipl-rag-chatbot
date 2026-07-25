from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from langchain_huggingface import HuggingFaceEmbeddings


class QdrantDB:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )

        self.client = QdrantClient(path="qdrant_db")

        self.collection_name = "ipl_documents"

    def get_vectorstore(self):

        vectorstore = QdrantVectorStore.from_existing_collection(
            embedding=self.embeddings,
            path="qdrant_db",
            collection_name=self.collection_name,
        )

        return vectorstore