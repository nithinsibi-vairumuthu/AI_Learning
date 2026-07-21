import numpy as np
def cosine_similarity(vector1, vector2):

    vector1 = np.array(vector1)

    vector2 = np.array(vector2)

    similarity = np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) *
        np.linalg.norm(vector2)
    )

    return similarity
from ollama import embed

sentence1 = "Docker was created by Solomon Hykes."

sentence2 = "Who invented Docker?"

sentence3 = "How to cook biryani?"

embedding1 = embed(
    model="nomic-embed-text",
    input=sentence1
)["embeddings"][0]

embedding2 = embed(
    model="nomic-embed-text",
    input=sentence2
)["embeddings"][0]

embedding3 = embed(
    model="nomic-embed-text",
    input=sentence3
)["embeddings"][0]

print(
    cosine_similarity(
        embedding1,
        embedding2
    )
)

print(
    cosine_similarity(
        embedding1,
        embedding3
    )
)