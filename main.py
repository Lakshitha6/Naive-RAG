from unittest import result


def main():

    

# ======================================================================================================
    #  Uncomment these at first run to make and store the vectorstore

    
    # from src.core import DocumentLoader, TextSplitter, config
    # from src.services.vectorstore import vector_db

    # # 1. Get the path from our global config
    # data_path = config["data"]["raw_path"]

    # # 2. Initialize and load
    # loader = DocumentLoader(data_path)
    # loaded_pdfs = loader.load_pdfs()

    # chunks_maker = TextSplitter(
    #     chunk_size=config["processing"]["chunk_size"],
    #     chunk_overlap=config["processing"]["chunk_overlap"]
    #     )
    
    # chunked_pdfs = chunks_maker.split_documents(loaded_pdfs)
    
    # # Make vector store and save at "data/vector_db"
    # vector_db.add_documents(chunked_pdfs)

# ======================================================================================================


    # Test by retrieving documents from vectordb

    # from src.services.vectorstore import vector_db

    # results = vector_db.similarity_search("What is recruitment selection?")
    # print(f"Found {len(results)} relevant chunks.")
    # print(f"Top result: {results[0].page_content[:200]}...")

# ======================================================================================================


# Test final RAG pipeline

    from src.pipeline import RAGPipeline

    rag_pipeline = RAGPipeline()

    while True:
        query = input("User: ")
        if query.lower() in ["exit", "quit"]:
            break

        print("AI: ", end="", flush=True)

        for chunk in rag_pipeline.get_chain().stream(query):
            print(chunk, end="", flush=True)
        
        print("\n" + "-"*30 + "\n")

if __name__ == "__main__":
    main()