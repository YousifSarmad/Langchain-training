"""
Example 1: Basic prompt -> LLM chain

Demonstrates the simplest LangChain building block: a PromptTemplate piped
into a chat model using LCEL (the `|` operator).

Run:
    uv run examples/01_basic_chain.py
"""
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

# Uncomment to use OpenAI instead of a local Ollama model:
# from langchain_openai import ChatOpenAI

load_dotenv()


def main() -> None:
    information = """
    Elon Reeve Musk is an international businessman and entrepreneur known for
    his leadership of Tesla, SpaceX, and X. Musk has been the wealthiest
    person in the world since 2021; as of May 2025, Forbes estimates his net
    worth to be US$424.7 billion.
    """

    summary_template = """
    Given the information below about a person, produce:
    1. A short (2-3 sentence) summary.
    2. Two interesting facts about them.

    Information: {information}
    """
    prompt = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatOllama(temperature=0, model="gemma3:270m")
    # llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")

    chain = prompt | llm
    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
