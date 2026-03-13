# ResumeGPT

ResumeGPT is a simple **Retrieval-Augmented Generation (RAG)** application that allows users to ask questions about a resume. The system indexes resume content into a vector database and uses an LLM to generate answers grounded in that information.

The project demonstrates a common modern AI architecture used in knowledge assistants and document search systems.

---

## Tech Stack

* Python
* FastAPI
* OpenAI API
* FAISS (Vector Database)
* LangChain (text chunking utilities)
* PyPDF (PDF parsing)

---

## Project Architecture

The system follows a typical **RAG pipeline**:

```
Resume PDF (.md / .txt documents)
   ↓
Text Extraction
   ↓
Chunking
   ↓
Embedding Generation
   ↓
Vector Storage (FAISS)
   ↓
Similarity Search
   ↓
LLM Prompt Construction
   ↓
Answer Generation
```

---

## Project Structure

```
ResumeGPT/
│
├── main.py              # FastAPI server + API endpoint
├── embedding.py         # Creates embeddings and stores them in FAISS
├── retrieval.py         # Retrieves relevant document chunks
├── chunking.py          # Splits documents into smaller pieces
├── requirements.txt     # Python dependencies
│
├── data/
│   └── resume.pdf                          # Resume used as knowledge source
│   └── DelegateU_README.txt                # DelegateU used as knowledge source
│   └── Discord_Arcade_README.md            # Discord Arcade used as knowledge source
│   └── GameEngine_README.md                # Game Engine used as knowledge source
│   └── ResumeGPT_README.md                 # Resume GPT used as knowledge source
│   └── SlimbClimb_Physics_System_README.md # SlimbClimb Physics System used as knowledge source
│
└── README.md
```

---

## How It Works

### 1. Document Loading

The system reads the resume from:

```
data/resume.pdf
```

Text is extracted from each PDF page using **PyPDF**.

---

### 2. Chunking

Long text is split into smaller sections using a recursive character splitter.

This improves retrieval accuracy because embeddings work best with smaller semantic units.

Example chunk size:

```
chunk_size = 500
chunk_overlap = 50
```

---

### 3. Embedding Generation

Each chunk is converted into a vector embedding using the OpenAI embeddings API.

```
model: text-embedding-3-small
```

These vectors represent the **semantic meaning** of the text.

---

### 4. Vector Storage

Embeddings are stored in a **FAISS vector index**, which allows fast similarity search.

When a user asks a question, the system:

1. Embeds the question
2. Searches the FAISS index
3. Returns the most relevant text chunks

---

### 5. Retrieval-Augmented Generation

The retrieved chunks are inserted into the prompt sent to the LLM.

Example prompt structure:

```
Context:
<retrieved chunks>

Question:
<user question>
```

The model then generates an answer using the provided context.

---

## Running the Project

### 1. Install dependencies

```
python -m pip install -r requirements.txt
```

---

### 2. Set OpenAI API Key

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

### 3. Start the server

```
python -m uvicorn main:app --reload
```

---

### 4. Open the API

```
http://127.0.0.1:8000/docs
```

Use the interactive FastAPI interface to test the `/ask` endpoint.

Example query:

```
What programming languages does Hunter know?
```

---

## Example Response

```
{
  "answer": "Hunter has experience with Python, FastAPI, and machine learning...",
  "context": [
    "Python developer with experience building backend APIs...",
    "Developed FastAPI applications..."
  ]
}
```

---

## Future Improvements

Possible extensions to this project:

* Persistent vector database
* Multi-document ingestion
* Streaming responses
* Chat interface
* Deployment with Docker
* Frontend UI for conversational interaction

---

## Purpose

This project demonstrates a **minimal RAG system** and serves as a learning example for:

* Vector databases
* Document retrieval
* LLM prompt engineering
* FastAPI-based AI services
