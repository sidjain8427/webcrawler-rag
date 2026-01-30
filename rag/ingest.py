from dotenv import load_dotenv

load_dotenv()

from rag.utils.crawler import load_page
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings


def scrape(url: str):

    URL = url
    PERSIST_DIR = "./chroma_langchain_db"

    embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

    vector_store = Chroma(
        collection_name="example_collection",
        embedding_function=embeddings,
        persist_directory=PERSIST_DIR,
    )

    docs = load_page(URL)

    print(f"Total characters: {len(docs[0].page_content)}")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )

    all_splits = text_splitter.split_documents(docs)

    print(f"Split into {len(all_splits)} chunks")

    ids = vector_store.add_documents(all_splits)

    print("✅ Ingestion complete")
    print(ids[:3])
    return True
