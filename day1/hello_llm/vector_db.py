from docx import Document
from ollama import embed

# Read document
doc = Document("documents/Docker.docx")

text = ""

for paragraph in doc.paragraphs:
    text += paragraph.text + "\n"

# Chunking
words = text.split()

chunk_size = 50
overlap = 10

chunks = []

start = 0

while start < len(words):

    end = start + chunk_size

    chunk = words[start:end]

    chunks.append(" ".join(chunk))

    start += chunk_size - overlap

# Mini Vector Database
vector_database = []

for index, chunk in enumerate(chunks, start=1):

    print(f"Generating embedding {index}/{len(chunks)}")

    embedding_response = embed(
        model="nomic-embed-text",
        input=chunk
    )

    vector_database.append(
        {
            "text": chunk,
            "embedding": embedding_response["embeddings"][0]
        }
    )

print("\n" + "=" * 60)
print("Mini Vector Database Created")
print("=" * 60)

print(f"Total Chunks : {len(vector_database)}")
print(f"Embedding Size : {len(vector_database[0]['embedding'])}")

print("\nFirst Chunk:")
print(vector_database[0]["text"])

print("\nFirst 10 Embedding Values:")
print(vector_database[0]["embedding"][:10])