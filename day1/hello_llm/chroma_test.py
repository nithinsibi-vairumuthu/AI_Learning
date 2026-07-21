import chromadb
from ollama import embed

client = chromadb.PersistentClient(path="./database")

collection = client.get_or_create_collection(
    name="docker_docs"
)

collection.add(
    ids=["1"],
    documents=[
        "Docker was created by Solomon Hykes."
    ],
    embeddings=[
        embed(
            model="nomic-embed-text",
            input="Docker was created by Solomon Hykes."
        )["embeddings"][0]
    ],
    metadatas=[
        {
            "source": "Docker.docx"
        }
    ]
)

print(collection.get())

question = input("Ask a question: ")

question_embedding = embed(
    model="nomic-embed-text",
    input=question
)["embeddings"][0]

results = collection.query(
    query_embeddings=[question_embedding],
    n_results=1
)

print(results)