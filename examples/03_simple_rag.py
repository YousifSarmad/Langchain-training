"""
Example 3: Simple RAG (Retrieval-Augmented Generation)

Loads the .txt files in data/sample_docs, chunks them, embeds them into an
in-memory FAISS vector store, and answers a question by retrieving the most
relevant chunks and feeding them to the LLM as context.

Run:
    uv run examples/03_simple_rag.py
"""
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# from langchain_openai import ChatOpenAI, OpenAIEmbeddings

load_dotenv()

DATA_DIR = Path(__file__).parent.parent / "data" / "sample_docs"


def load_documents() -> list[str]:
    texts = []
    for path in sorted(DATA_DIR.glob("*.txt")):
        texts.append(path.read_text())
    return texts


def format_docs(docs) -> str:
    return "\n\n".join(doc.page_content for doc in docs)


def main() -> None:
    raw_texts = load_documents()

    splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)
    chunks = splitter.create_documents(raw_texts)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    # embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    vector_store = FAISS.from_documents(chunks, embeddings)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    prompt = ChatPromptTemplate.from_template(
        """Answer the question using only the context below. If the context
        doesn't contain the answer, say you don't know.

        Context:
        {context}

        Question: {question}
        """
    )

    llm = ChatOllama(temperature=0, model="llama3.1")
    # llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    question = "What are the three stages of a RAG pipeline?"
    answer = chain.invoke(question)

    print(f"Q: {question}\n")
    print(f"A: {answer}")


if __name__ == "__main__":
    main()
