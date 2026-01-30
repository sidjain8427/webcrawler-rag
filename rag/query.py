from dotenv import load_dotenv

load_dotenv()

from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.agents import create_agent
from pydantic import BaseModel, Field
from langchain.tools import tool

PERSIST_DIR = "./chroma_langchain_db"

model = ChatOpenAI(model="gpt-4o-mini")
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

vector_store = Chroma(
    collection_name="example_collection",
    embedding_function=embeddings,
    persist_directory=PERSIST_DIR,
)


class QueryResponse(BaseModel):
    """Output structure for query results."""

    success: bool = Field(description="True if query succeeded, else False")
    data: str | None = Field(
        default=None,
        description="Retrieved answer when success=True",
    )
    error: str | None = Field(
        default=None,
        description="Error message when success=False",
    )


@tool
def retrieve_context(query: str):
    "get the similarity search result from the vector db"
    retrieved_docs = vector_store.similarity_search(query, k=3)

    serialized = "\n\n".join(
        f"Source: {doc.metadata}\nContent: {doc.page_content}"
        for doc in retrieved_docs)

    return serialized, retrieved_docs


tools = [retrieve_context]

# while True:
#     query = input("\nAsk: ")

#     if query == "exit":
#         break


def answer_query(query: str) -> QueryResponse:

    prompt = (
        "You have access to a tool that retrieves context from Novagito website. "
        "Use ONLY the tool results to answer.")

    agent = create_agent(model,
                         tools,
                         system_prompt=prompt,
                         response_format=QueryResponse)

    result = agent.invoke({"messages": [{"role": "user", "content": query}]})

    return result
