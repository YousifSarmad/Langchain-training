"""
Example 2: Tool-calling agent

Demonstrates giving an LLM tools it can decide to call: a calculator and a
text-analysis tool. The agent reasons about which tool (if any) to invoke,
calls it, and folds the result back into its answer.

Note: tool calling requires a model that supports function/tool calling.
`gemma3:270m` is too small for reliable tool use -- swap in a tool-calling
capable model (e.g. `llama3.1` locally via Ollama, or `gpt-4o-mini` via
OpenAI) to actually see the agent invoke tools.

Run:
    uv run examples/02_agent_with_tool.py
"""
from dotenv import load_dotenv
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

# from langchain_openai import ChatOpenAI

load_dotenv()


@tool
def calculator(expression: str) -> str:
    """Evaluate a simple arithmetic expression, e.g. '12 * (4 + 3)'."""
    try:
        # Restricted eval: digits, operators, and parentheses only.
        allowed = set("0123456789.+-*/() ")
        if not set(expression) <= allowed:
            return "Error: expression contains disallowed characters."
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as exc:  # noqa: BLE001
        return f"Error evaluating expression: {exc}"


@tool
def word_count(text: str) -> str:
    """Count the number of words in a piece of text."""
    return str(len(text.split()))


def main() -> None:
    tools = [calculator, word_count]

    llm = ChatOllama(temperature=0, model="llama3.1")
    # llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant. Use tools when they "
                       "would give a more accurate answer than reasoning "
                       "alone."),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ]
    )

    agent = create_tool_calling_agent(llm, tools, prompt)
    executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

    result = executor.invoke(
        {"input": "What is (18 * 7) - 25, and how many words are in the "
                  "question 'What is the capital of France'?"}
    )
    print("\nFinal answer:", result["output"])


if __name__ == "__main__":
    main()
