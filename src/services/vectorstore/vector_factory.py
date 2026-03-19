from .vector_provider import ChromaProvider
from src.core import config

class VectorStoreFactory:

    @staticmethod
    def create(config: dict, embedding_service):
        active_vector_provider = config["vectorstore"]["active_provider"]
        spec = config["vectorstore"]["providers"][active_vector_provider]

        if active_vector_provider == "chroma":
            return ChromaProvider(
                embedding_service=embedding_service,
                persist_directory=spec["persist_directory"],
                collection_name=spec["collection_name"]
            )
        
        # add -- if active_provider == "weaviate/ qdrant" -- as needed.

        else:
            raise ValueError(f"Vector Store provider {active_vector_provider} not supported.")