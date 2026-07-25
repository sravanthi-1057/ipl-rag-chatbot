from langchain_huggingface import HuggingFaceEmbeddings


class Embedder:

    def __init__(self):
        self.embedding_model = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )

    def embed_documents(self, texts):
        """
        Generate embeddings for multiple text chunks.
        """
        return self.embedding_model.embed_documents(texts)

    def embed_query(self, query):
        """
        Generate embedding for a user query.
        """
        return self.embedding_model.embed_query(query)