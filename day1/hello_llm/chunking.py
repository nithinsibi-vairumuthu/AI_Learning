from docx import Document

# -----------------------------
# Read Word Document
# -----------------------------
doc = Document("documents/Docker.docx")

text = ""

for paragraph in doc.paragraphs:
    text += paragraph.text + "\n"

# -----------------------------
# Convert text into words
# -----------------------------
words = text.split()

print(f"Total Words: {len(words)}")

# -----------------------------
# Chunk Settings
# -----------------------------
chunk_size = 50
overlap = 10

chunks = []

# -----------------------------
# Create Chunks
# -----------------------------
start = 0

while start < len(words):

    end = start + chunk_size

    chunk = words[start:end]

    chunks.append(" ".join(chunk))

    start += chunk_size - overlap

# -----------------------------
# Display Chunks
# -----------------------------
print(f"\nTotal Chunks: {len(chunks)}\n")

for index, chunk in enumerate(chunks, start=1):

    print("=" * 60)
    print(f"Chunk {index}")
    print("=" * 60)

    print(chunk)
    print()