from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

# ----------------------------
# Load PDF
# ----------------------------

print("Loading PDF...")

reader = PdfReader("docs/probability_statistics.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text

print("PDF Loaded Successfully!")
print(f"Total Characters: {len(text)}")


# ----------------------------
# Split Text
# ----------------------------

chunk_size = 1200
overlap = 300

chunks = []

start = 0

while start < len(text):

    end = start + chunk_size

    chunks.append(text[start:end])

    start += chunk_size - overlap

print(f"Total Chunks: {len(chunks)}")


# ----------------------------
# Load Embedding Model
# ----------------------------

print("Loading Embedding Model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding Model Loaded!")


# ----------------------------
# Create ChromaDB
# ----------------------------

client = chromadb.PersistentClient(path="db")

collection = client.get_or_create_collection(
    name="probability_book"
)

print("Database Ready!")


# ----------------------------
# Store Chunks
# ----------------------------

print("Creating Embeddings...")

for i, chunk in enumerate(chunks):

    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(i)],
        documents=[chunk],
        embeddings=[embedding]
    )

    print(f"Stored Chunk {i+1}/{len(chunks)}")

print("\n===================================")
print("Knowledge Base Created Successfully!")
print("===================================")