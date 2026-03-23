import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("embeddings/video_index.faiss")

# Load metadata
with open("embeddings/metadata.json", "r") as f:
    metadata = json.load(f)

# Ask question
query = input("Ask a question about the videos: ")

# Convert question to embedding
query_vector = model.encode([query])

# Search
k = 3
distances, indices = index.search(np.array(query_vector), k)

print("\nTop Results:\n")

for i in indices[0]:
    result = metadata[i]

    print("Video:", result["video_id"])
    print("Timestamp:", result["start_time"], "-", result["end_time"])
    print("Text:", result["text"])
    print("------")