from .vector_base import BaseVectorStore
from langchain_chroma import Chroma
from langchain_core.documents import Document
from pathlib import Path

class ChromaProvider(BaseVectorStore):

    def __init__(self, embedding_service, persist_directory: str, collection_name: str):

        persist_path = Path(persist_directory)
        if not persist_path.exists():
            print(f"Creating vector storage directory at: {persist_path}")
            persist_path.mkdir(parents=True, exist_ok=True)

        self._db = Chroma(
            collection_name=collection_name,
            embedding_function=embedding_service,
            persist_directory=persist_directory
        )

    def add_documents(self, documents: list[Document]):
        print(f"Adding {len(documents)} documents to Chroma...")
        
        self._db.add_documents(documents=documents)

    def similarity_search(self, query: str, k: int = 3) -> list[Document]:
        return self._db.similarity_search(query=query, k=k)
    

# class QdrantProvider, Weaviate ...  should define as above if wants to use instead Chroma