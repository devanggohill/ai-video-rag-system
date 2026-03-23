import numpy as np
import faiss
import json

# Load embeddings
embeddings = np.load("embeddings/embeddings.npy")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# Add vectors
index.add(embeddings)

# Save index
faiss.write_index(index, "embeddings/video_index.faiss")

print("FAISS index created successfully")