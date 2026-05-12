import os
import chromadb
from chromadb.utils import embedding_functions
from app.core.settings import settings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_DIR = os.path.join(BASE_DIR, settings.VECTOR_DB_PATH.replace("./", ""))

client = chromadb.PersistentClient(path=DB_DIR)

embedding_function = embedding_functions.DefaultEmbeddingFunction()

def retrieve_context(query: str) -> str:
    """
    Retrieve the single most relevant chunk for a given query.
    Returns empty string if the relevance distance exceeds 1.2.
    """
    collection = client.get_or_create_collection(
        name="faq",
        embedding_function=embedding_function
    )

    if collection.count() == 0:
        return ""

    results = collection.query(
        query_texts=[query],
        n_results=1
    )

    documents = results.get("documents", [[]])[0]
    distances = results.get("distances", [[]])[0]

    if not documents:
        return ""

    doc = documents[0]
    dist = distances[0]

    print("RAW DOCS:", doc)
    print("DISTANCE:", dist)

    if dist > 1.2:
        print("LOW RELEVANCE:", dist)
        return ""

    return doc