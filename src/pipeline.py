from src.services.vectorstore import vector_db
from src.services.llm import llm_service

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


class RAGPipeline:

    def __init__(self):
        self.retriever = vector_db._db.as_retriever(kwargs={"k":3})
        self.llm = llm_service._llm

        self.template = """

                    Answer the question based only on the following context:
                    {context}

                    Question: {question}

                    """
        
        self.prompt = ChatPromptTemplate.from_template(self.template)

        self.chain = (
            {
                "context": self.retriever | self._format_docs , "question": RunnablePassthrough()
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    
    def _format_docs(self, docs):
        """Helper funtion to join retrieved documents into a single string"""
        return "\n\n".join(doc.page_content for doc in docs)
    
    def get_chain(self):
        """Returns the raw chain object for streaming."""
        return self.chain