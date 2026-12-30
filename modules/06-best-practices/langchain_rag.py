"""The same RAG flow written with LangChain, using this project's hybrid search.

uv run --group learn python modules/06-best-practices/langchain_rag.py "What is MRR?"
"""

import sys

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.retrievers import BaseRetriever
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.rag import INSTRUCTIONS
from ragapp.search import build_searcher, fastembed_embedder


class HybridRetriever(BaseRetriever):
    searcher: object
    limit: int = 5

    def _get_relevant_documents(self, query: str, *, run_manager) -> list[Document]:
        return [
            Document(page_content=f"{d['question']}\n{d['answer']}", metadata={"id": d["id"]})
            for d in self.searcher.search(query, limit=self.limit)
        ]


def build_chain(retriever: BaseRetriever, llm):
    prompt = ChatPromptTemplate.from_messages(
        [("system", INSTRUCTIONS), ("human", "QUESTION: {question}\n\nCONTEXT:\n{context}")]
    )
    context = retriever | (lambda docs: "\n\n".join(d.page_content for d in docs))
    inputs = {"context": context, "question": RunnablePassthrough()}
    return inputs | prompt | llm | StrOutputParser()


def main(question: str) -> None:
    settings = get_settings()
    documents = fetch_documents(settings.data_source)
    embed = fastembed_embedder(settings.embedding_model)
    retriever = HybridRetriever(searcher=build_searcher("hybrid", documents, embed))
    llm = ChatOpenAI(
        model=settings.llm_model, api_key=settings.openai_api_key, base_url=settings.llm_base_url
    )
    print(build_chain(retriever, llm).invoke(question))


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "What is mean reciprocal rank?")
