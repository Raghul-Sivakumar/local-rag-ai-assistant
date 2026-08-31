import chromadb
from sentence_transformers import SentenceTransformer
import ollama

# ----------------------------
# Load Embedding Model
# ----------------------------

print("Loading Embedding Model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# ----------------------------
# Connect to ChromaDB
# ----------------------------

print("Connecting to ChromaDB...")

client = chromadb.PersistentClient(path="db")

collection = client.get_collection("probability_book")

print("Knowledge Base Loaded!")

print("\n========== LOCAL RAG READY ==========\n")

while True:

    question = input("Ask a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    # Convert question into embedding
    query_embedding = model.encode(question).tolist()

    # Search database
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    documents = results["documents"][0]

    context = "\n\n".join(documents)

    print("\nRetrieved Context Found.\n")
    print("Generating Answer...\n")

    prompt = f"""
You are an AI assistant.

Answer ONLY using the following context.

If the answer is not available, reply exactly:

I couldn't find that information in the uploaded document.

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="probability-rag",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("=" * 70)
    print("ANSWER")
    print("=" * 70)
    print(response["message"]["content"])
    print("=" * 70)