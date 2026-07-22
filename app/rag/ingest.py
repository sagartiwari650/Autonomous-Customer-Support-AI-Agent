from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter


from langchain_huggingface import (
    HuggingFaceEmbeddings,
)

from langchain_community.vectorstores import (
    FAISS,
)

from app.config import (
    DOCUMENTS_PATH,
    FAISS_INDEX_PATH,
    EMBEDDING_MODEL,
)


class RAGIngest:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100,
        )

    def load_documents(self):

        documents = []

        for pdf in Path(DOCUMENTS_PATH).glob("*.pdf"):

            print(f"Loading {pdf.name}")

            loader = PyPDFLoader(str(pdf))

            docs = loader.load()

            for doc in docs:

                doc.metadata["source_file"] = pdf.name

            documents.extend(docs)

        return documents

    def split_documents(self, documents):

        return self.splitter.split_documents(
            documents
        )

    def build_index(self):

        docs = self.load_documents()

        print(f"\nLoaded {len(docs)} pages")

        chunks = self.split_documents(docs)

        print(f"Created {len(chunks)} chunks")

        vector_db = FAISS.from_documents(
            chunks,
            self.embeddings,
        )

        vector_db.save_local(
            FAISS_INDEX_PATH
        )

        print("\n✅ FAISS Index Created Successfully")


if __name__ == "__main__":

    RAGIngest().build_index()