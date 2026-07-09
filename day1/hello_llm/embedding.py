from ollama import embed

response = embed(
    model="nomic-embed-text",
    input="Docker was created by Solomon Hykes."
)

vector = response["embeddings"][0]

print(type(vector))
print(len(vector))
print(vector[:10])