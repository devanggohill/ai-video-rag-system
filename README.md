# 🎥 AI Video Question Answering System (RAG)

## 🚀 Overview

This project is an **AI-powered Video Question Answering System** built using **Retrieval-Augmented Generation (RAG)**.
It allows users to ask questions about video content and receive intelligent answers based on video transcripts.

Instead of relying on pre-trained knowledge alone, the system retrieves relevant video transcript segments and generates answers using a local Large Language Model.

---

## 🧠 System Architecture

```
User Query
    ↓
Query Embedding (Sentence Transformers)
    ↓
FAISS Vector Search (Similarity Matching)
    ↓
Top-K Relevant Transcript Chunks
    ↓
Prompt Construction
    ↓
LLM (Ollama - TinyLlama)
    ↓
Final Answer Generation
```

---

## ⚙️ Workflow Explanation

### 1. Video Transcription

* Videos are converted into text transcripts.
* Each transcript contains timestamps and spoken content.

### 2. Chunking

* Transcripts are divided into smaller meaningful chunks.
* Each chunk contains:

  * Video ID
  * Start time
  * End time
  * Text

### 3. Embedding Generation

* Each chunk is converted into vector embeddings using:

  * `all-MiniLM-L6-v2` (Sentence Transformers)
* These embeddings capture semantic meaning.

### 4. Vector Storage (FAISS)

* All embeddings are stored in a FAISS index.
* Enables fast similarity search for queries.

### 5. Query Processing

* User question is converted into embedding.
* FAISS retrieves top-K relevant chunks.

### 6. Answer Generation (LLM)

* Retrieved chunks are passed as context to:

  * **Ollama (TinyLlama model)**
* Model generates answer based only on retrieved context.

---

## 🛠️ Tech Stack

* **Python**
* **FAISS** – Vector similarity search
* **Sentence Transformers** – Embeddings
* **Ollama (TinyLlama)** – Local LLM
* **NumPy**
* **JSON**

---

## 📂 Project Structure

```
video_rag_project/
│── transcripts/              # Raw video transcripts
│── chunks/                   # Processed transcript chunks
│── embeddings/               # FAISS index + metadata
│── videos/                   # Input video files (ignored in Git)
│
│── rag_query.py              # Main query system
│── create_embeddings.py      # Embedding generation + FAISS
│── chunk_transcripts.py      # Chunking logic
│── transcribe_videos.py      # Video → text
│
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Generate chunks

```
python chunk_transcripts.py
```

### 3. Create embeddings

```
python create_embeddings.py
```

### 4. Run the system

```
python rag_query.py
```

---

## 💡 Example Usage

**Input Question:**

```
What does the video explain about inheritance?
```

**System Output:**

* Retrieves relevant video segments
* Displays timestamps
* Generates AI-based answer

---

## 🎯 Features

* 🔍 Semantic search over video transcripts
* ⚡ Fast retrieval using FAISS
* 🧠 Context-aware answer generation
* 💻 Fully local LLM (privacy-friendly)
* 🎥 Works on real video data

---

## ⚠️ Limitations

* Depends on transcript quality
* If context is missing, answer may be incomplete
* Small LLM (TinyLlama) may limit answer depth

---

## 🚀 Future Improvements

* Hybrid search (Keyword + Semantic)
* Better chunking strategy
* Reranking of results
* GUI interface (Tkinter / Web App)
* Use larger LLM for better accuracy

---

## 🎓 Key Learning Outcomes

* Built a complete **RAG pipeline**
* Learned **vector databases (FAISS)**
* Implemented **semantic search**
* Integrated **local LLM (Ollama)**
* Understood real-world AI system design

---

## 👨‍💻 Author

**Devang Gohil**

* AI & Data Science Student
* Passionate about AI Systems & Real-world Applications

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
