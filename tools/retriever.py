from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore


# Load once
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

vectorstore = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    path="qdrant_db",
    collection_name="ipl_documents",
)


class Retriever:

    def search(self, query, k=3):

        return vectorstore.similarity_search_with_score(
            query,
            k=k
        )