from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

def get_db():
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    db = Chroma(
        persist_directory="storage/chroma_db",
        embedding_function=embeddings
    )

    return db