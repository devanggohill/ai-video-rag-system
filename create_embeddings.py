import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

CHUNK_FOLDER = "chunks"
EMBED_FOLDER = "embeddings"

os.makedirs(EMBED_FOLDER, exist_ok=True)

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []
metadata = []

# 🔥 Load all chunks
for file in os.listdir(CHUNK_FOLDER):

    if file.endswith(".json"):

        path = os.path.join(CHUNK_FOLDER, file)

        with open(path, "r", encoding="utf-8") as f:
            chunks = json.load(f)

        for chunk in chunks:
            text = chunk["text"].strip()

            # ❌ Skip weak chunks
            if len(text) < 30:
                continue

            documents.append(text)
            metadata.append(chunk)

# 🔥 Batch embedding (FAST)
print("Creating embeddings...")
embeddings = model.encode(documents, show_progress_bar=True)

# Convert to numpy
embeddings = np.array(embeddings).astype("float32")

# 🔥 Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# Save FAISS index
faiss.write_index(index, os.path.join(EMBED_FOLDER, "video_index.faiss"))

# Save metadata
with open(os.path.join(EMBED_FOLDER, "metadata.json"), "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=4)

print("✅ Embeddings + FAISS index created successfully!")