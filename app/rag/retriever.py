from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.vectorstores import FAISS

from app.config import (
    EMBEDDING_MODEL,
    FAISS_INDEX_PATH,
)


class RAGRetriever:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

        self.db = FAISS.load_local(
            FAISS_INDEX_PATH,
            self.embeddings,
            allow_dangerous_deserialization=True,
        )

        self.retriever = self.db.as_retriever(
            search_kwargs={
                "k": 3
            }
        )

    def retrieve(self, query: str):

        return self.retriever.invoke(query)

    def retrieve_context(self, query: str):

        docs = self.retrieve(query)

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        return context

    def similarity_search(self, query: str, k: int = 3):

        return self.db.similarity_search(
            query,
            k=k,
        )