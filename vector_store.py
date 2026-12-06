from langchain_community.embeddings.fastembed import (
    FastEmbedEmbeddings
)
from langchain_chroma import Chroma

from config import EMBEDDING_MODEL, TOP_K


def create_vector_store(chunks):

    embeddings = FastEmbedEmbeddings(
        model_name=EMBEDDING_MODEL,
        threads=2
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="intellidocs"
    )

    return vector_store


def retrieve_documents(vector_store, question):

    results = vector_store.similarity_search(
        question,
        k=TOP_K
    )

    return results