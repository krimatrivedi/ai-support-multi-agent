import os
import chromadb
from chromadb.utils import embedding_functions
from app.core.settings import settings

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FAQ_PATH = os.path.join(BASE_DIR, "knowledge_base", "faq.txt")
DB_DIR = os.path.join(BASE_DIR, settings.VECTOR_DB_PATH.replace("./", ""))

def run_ingestion():
    """Load faq.txt, convert into documents, and store in Chroma vector DB."""
    print(f"Loading documents from {FAQ_PATH}...")
    
    if not os.path.exists(FAQ_PATH):
        print(f"Error: {FAQ_PATH} not found.")
        return

    with open(FAQ_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Convert into documents (chunks)
    # Splitting by double newline as each FAQ entry is separated this way
    chunks = [c.strip() for c in content.split("\n\n") if c.strip()]
    
    if not chunks:
        print("No content found in faq.txt.")
        return

    print(f"Converted into {len(chunks)} documents.")

    # Initialize Chroma client
    client = chromadb.PersistentClient(path=DB_DIR)
    embedding_function = embedding_functions.DefaultEmbeddingFunction()
    
    # Clear existing data by deleting the collection
    try:
        client.delete_collection(name="faq")
        print("Cleared existing 'faq' collection.")
    except Exception:
        # Collection might not exist yet
        pass
        
    # Create fresh collection
    collection = client.create_collection(name="faq", embedding_function=embedding_function)
    
    ids = [f"faq_{i}" for i in range(len(chunks))]
    
    print("Storing in Chroma vector DB...")
    collection.upsert(
        documents=chunks,
        ids=ids
    )
    
    print(f"Successfully populated DB with {collection.count()} entries.")

if __name__ == "__main__":
    run_ingestion()
