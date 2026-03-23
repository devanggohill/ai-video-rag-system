import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer
import ollama

# Load embedding model
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("embeddings/video_index.faiss")

# Load metadata
with open("embeddings/metadata.json", "r") as f:
    metadata = json.load(f)

# Ask question
query = input("Ask a question about the videos: ")

# Convert query to embedding
query_vector = embed_model.encode([query])

# Search top chunks
k = 3
distances, indices = index.search(np.array(query_vector), k)

context = ""

print("\nRelevant Video Parts:\n")

for i in indices[0]:
    result = metadata[i]

    # ✅ IMPROVED CONTEXT
    chunk = f"""
Video: {result['video_id']}
Timestamp: {result['start_time']} - {result['end_time']}
Text: {result['text']}
"""
    context += chunk

    print("Video:", result["video_id"])
    print("Timestamp:", result["start_time"], "-", result["end_time"])
    print("Text:", result["text"])
    print("------")

# ✅ IMPROVED PROMPT
prompt = f"""
You are an AI assistant that answers questions ONLY using the given video transcript context.

STRICT RULES:
- Answer ONLY from the context
- Do NOT use outside knowledge
- Keep answer simple and clear
- Mention the video title and timestamp in the answer

Context:
{context}

Question:
{query}

Answer:
"""

# Call Ollama
response = ollama.chat(
    model="tinyllama",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\nAI Answer:\n")
print(response["message"]["content"])