
from sklearn.metrics.pairwise import cosine_similarity

from studybuddy.kb import get_embeddings

sentences = [
    "Python is a popular programming language.",
    "Python is widely used for software development.",
    "Programmers use Python to build applications.",
    "Gardening requires watering plants regularly.",
    "The solar system contains planets and stars.",
    "Cooking requires ingredients and proper heat."
]

# Generate embeddings
embeddings = get_embeddings()
vectors = embeddings.embed_documents(sentences)

# Calculate pairwise cosine similarity
similarity_matrix = cosine_similarity(vectors)

print("TOTAL SENTENCES:", len(sentences))
print("\nPAIRWISE COSINE SIMILARITY\n")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = similarity_matrix[i][j]

        if i < 3 and j < 3:
            category = "RELATED"
        elif i >= 3 and j >= 3:
            category = "UNRELATED"
        else:
            category = "CROSS-TOPIC"

        print(f"\n{category}")
        print(f"Sentence 1: {sentences[i]}")
        print(f"Sentence 2: {sentences[j]}")
        print(f"Similarity: {score:.4f}")