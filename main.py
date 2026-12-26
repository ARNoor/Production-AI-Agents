from dotenv import load_dotenv
load_dotenv()

from langchain_core import __version__ as core_version
from langgraph.version import __version__ as lg_version
from langchain_groq import ChatGroq


def main():
    print("Hello from langc-course!")
    print(f"LangChain Core version: {core_version}")
    print(f"LangGraph version: {lg_version}")

    # Testing the Groq API key
    llm = ChatGroq(model="qwen/qwen3.8-27b")
    response = llm.invoke("Say hello in one sentence.")
    print(response.content)
    print("Setup complete!")

if __name__ == "__main__":
    main()