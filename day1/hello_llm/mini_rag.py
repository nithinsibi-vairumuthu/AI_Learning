from docx import Document
from ollama import embed, chat
import numpy as np

# ============================================================
# STEP 1 - Read Word Document
# ============================================================

print("\nReading document...")

doc = Document("documents/Docker.docx")

text = ""

for paragraph in doc.paragraphs:
    text += paragraph.text + "\n"

# ============================================================
# STEP 2 - Chunking
# ============================================================

print("Creating chunks...")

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

print(f"Total Chunks : {len(chunks)}")

# ============================================================
# STEP 3 - Generate Embeddings
# ============================================================

print("\nGenerating embeddings...")

vector_database = []

for index, chunk in enumerate(chunks, start=1):

    print(f"Embedding {index}/{len(chunks)}")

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

print("\nVector Database Ready!")

# ============================================================
# STEP 4 - Cosine Similarity Function
# ============================================================

def cosine_similarity(vector1, vector2):

    vector1 = np.array(vector1)
    vector2 = np.array(vector2)

    similarity = np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) *
        np.linalg.norm(vector2)
    )

    return similarity


# ============================================================
# STEP 5 - Chat Loop
# ============================================================

print("\n======================================")
print(" Mini RAG Chatbot ")
print("======================================")
print("Type 'exit' to quit.\n")

while True:

    question = input("You : ")

    if question.lower() == "exit":
        break

    # -----------------------------------
    # Create Question Embedding
    # -----------------------------------

    question_embedding = embed(
        model="nomic-embed-text",
        input=question
    )["embeddings"][0]

    # -----------------------------------
    # Semantic Search
    # -----------------------------------

    best_score = -1
    best_chunk = ""

    for item in vector_database:

        score = cosine_similarity(
            question_embedding,
            item["embedding"]
        )

        if score > best_score:

            best_score = score
            best_chunk = item["text"]

    print("\n--------------------------------------")
    print(f"Similarity Score : {best_score:.4f}")
    print("--------------------------------------")
    print("Retrieved Chunk:\n")
    print(best_chunk)

    # -----------------------------------
    # Ask LLM
    # -----------------------------------

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": f"""
You are an expert Docker trainer.

Answer ONLY from the provided context.

If the answer is not available in the context,
say:
'I don't have enough information in the document.'

Context:

{best_chunk}
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("\n======================================")
    print("🤖 AI")
    print("======================================")
    print(response.message.content)
    print()