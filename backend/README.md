# Full-Stack RAG Chatbot | React, FastAPI, LangChain & ChromaDB

A full-stack **Retrieval-Augmented Generation (RAG) application** that enables users to upload PDF documents and interact with their content through an AI-powered conversational interface.

The application combines **React, FastAPI, LangChain, ChromaDB and OpenRouter** to provide document ingestion, text processing, semantic search, context-aware answer generation and real-time streaming responses with source citations.

## Features

- **PDF Document Upload:** Upload PDF documents through an interactive React interface.
- **Document Processing:** Extract text from PDFs and divide it into smaller, overlapping chunks using LangChain.
- **Text Embeddings:** Generate vector embeddings for document chunks through the OpenRouter API.
- **Vector Database:** Store document embeddings and metadata in ChromaDB.
- **Semantic Search:** Retrieve relevant document content based on the meaning of user queries.
- **Retrieval-Augmented Generation:** Use retrieved document context to generate relevant, context-aware answers.
- **AI-Powered Chat:** Ask natural-language questions about uploaded documents.
- **Streaming Responses:** Display AI-generated answers progressively using NDJSON streaming.
- **Source Citations:** Provide document names and page references alongside generated answers.
- **REST API:** FastAPI endpoints for document uploads and conversational queries.
- **Modular Architecture:** Separate frontend, backend, database and AI processing components.

## Technology Stack

### Backend
- **Python** – Core programming language
- **FastAPI** – REST API development
- **LangChain** – RAG orchestration and document processing
- **LangChain Community** – PDF document loading
- **LangChain Text Splitters** – Text chunking and preprocessing
- **LangChain Chroma** – Vector database integration
- **ChromaDB** – Vector storage and similarity search
- **OpenRouter API** – LLM inference and embedding API access
- **PyPDF** – PDF text extraction

### Frontend
- **React 19** – Component-based user interface
- **JavaScript (ES6+)** – Frontend functionality
- **Vite** – Frontend development server and build tool
- **HTML5 & CSS3** – UI structure and styling

### AI & RAG Concepts
- Retrieval-Augmented Generation (RAG)
- Text Embeddings
- Semantic Search
- Vector Similarity Search
- Large Language Models (LLMs)
- Context-Aware Question Answering
- Document Retrieval and Citation

## System Architecture

```text
                  USER
                    |
                    v
             REACT FRONTEND
                    |
             PDF Upload / Query
                    |
                    v
              FASTAPI BACKEND
                    |
          +---------+----------+
          |                    |
          v                    v
    PDF INGESTION          CHAT QUERY
          |                    |
          v                    v
    PDF EXTRACTION       LANGCHAIN RAG
          |                    |
          v                    v
    TEXT CHUNKING        QUERY EMBEDDING
          |                    |
          v                    v
    DOCUMENT                 CHROMADB
    EMBEDDINGS             SIMILARITY SEARCH
          |                    |
          v                    v
       CHROMADB           CONTEXT RETRIEVAL
                               |
                               v
                        OPENROUTER LLM
                               |
                               v
                        GENERATED ANSWER
                          + CITATIONS
                               |
                               v
                         REACT FRONTEND
```

## Project Structure

```text
RAG-CHATBOT/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes_chat.py
│   │   │   └── routes_upload.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── logger.py
│   │   │
│   │   ├── db/
│   │   │   └── vector_store.py
│   │   │
│   │   ├── services/
│   │   │   ├── embeddings.py
│   │   │   ├── ingestion.py
│   │   │   └── retrieval_qa.py
│   │   │
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── README.md
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── ChatWindow.jsx
│   │   │   └── UploadModal.jsx
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── render.yaml
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.9 or higher
- Node.js and npm
- Git
- OpenRouter API key

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RAG-CHATBOT
```

### 2. Backend Setup

Navigate to the project root and create a Python virtual environment:

**Windows PowerShell:**

```powershell
cd backend

python -m venv venv

.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend/` directory.

Add the following configuration:

```env
OPENAI_API_KEY=your_openrouter_api_key
CHUNK_SIZE=512
CHUNK_OVERLAP=64
```

The API key is used to authenticate requests to OpenRouter.

**Important:** Never upload your `.env` file or API credentials to GitHub.

### 4. Start the Backend Server

From the project root, run:

```powershell
python -m uvicorn app.main:app --app-dir backend --reload
```

Backend URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### 5. Frontend Setup

Open a new terminal and navigate to the frontend directory:

```powershell
cd frontend
```

Install frontend dependencies:

```powershell
npm install
```

Start the React development server:

```powershell
npm run dev
```

Frontend URL:

http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health check |
| POST | `/api/upload` | Upload and process PDF documents |
| POST | `/api/chat` | Ask questions about uploaded documents |

## Configuration

| Environment Variable | Description | Default |
|---|---|---|
| `OPENAI_API_KEY` | OpenRouter API key | — |
| `CHUNK_SIZE` | Number of characters per text chunk | 512 |
| `CHUNK_OVERLAP` | Overlapping characters between chunks | 64 |

## Future Enhancements

- Support for additional document formats.
- Improved conversational memory.
- Enhanced document management and filtering.
- Advanced citation visualization.
- Retrieval reranking for improved search relevance.
- User authentication and personalized document collections.

