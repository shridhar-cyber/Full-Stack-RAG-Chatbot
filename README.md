# Full-Stack RAG Chatbot | React, FastAPI, LangChain & ChromaDB

A full-stack **Retrieval-Augmented Generation (RAG) application** that enables users to upload PDF documents and interact with their content through an AI-powered conversational interface.

The application combines **React, FastAPI, LangChain, ChromaDB and OpenRouter** to provide document ingestion, text processing, semantic search, context-aware answer generation and streaming responses with source citations.

## Features

- **PDF Document Upload:** Upload PDF documents through an interactive web interface.
- **Document Processing:** Extract text from PDFs and split content into smaller overlapping chunks using LangChain.
- **Text Embeddings:** Generate vector embeddings through the OpenRouter API.
- **Vector Storage:** Store document embeddings and metadata in ChromaDB.
- **Semantic Search:** Retrieve relevant document content based on user queries.
- **Retrieval-Augmented Generation:** Generate context-aware answers using retrieved document information.
- **AI-Powered Chat:** Ask natural-language questions about uploaded documents.
- **Streaming Responses:** Display generated answers progressively using NDJSON streaming.
- **Source Citations:** Include document names and page references with generated answers.
- **REST API:** FastAPI endpoints for document uploads and chat interactions.
- **Full-Stack Architecture:** Separate React frontend and Python backend.

## Technology Stack

### Frontend
- React 19
- JavaScript (ES6+)
- Vite
- HTML5
- CSS3
- Fetch API

### Backend
- Python
- FastAPI
- Uvicorn
- REST APIs

### AI and RAG Framework
- LangChain
- LangChain Community
- LangChain Text Splitters
- LangChain Chroma
- Retrieval-Augmented Generation (RAG)
- Text Embeddings
- Semantic Search

### Database and AI Services
- ChromaDB – Vector database
- OpenRouter – LLM and embedding API access
- PyPDF – PDF document processing

## System Architecture

```text
                 USER
                   |
                   v
             REACT FRONTEND
                   |
            PDF UPLOAD / QUERY
                   |
                   v
             FASTAPI BACKEND
                   |
          +--------+--------+
          |                 |
          v                 v
     PDF INGESTION      CHAT QUERY
          |                 |
          v                 v
     PDF EXTRACTION    LANGCHAIN RAG
          |                 |
          v                 v
     TEXT CHUNKING     QUERY EMBEDDING
          |                 |
          v                 v
     DOCUMENT          CHROMADB SEARCH
     EMBEDDINGS              |
          |                 v
          v             CONTEXT RETRIEVAL
       CHROMADB              |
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

Navigate to the backend directory:

```powershell
cd backend
```

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend/` directory:

```env
OPENAI_API_KEY=your_openrouter_api_key
CHUNK_SIZE=512
CHUNK_OVERLAP=64
```

The API key is used for authentication with OpenRouter.

**Security:** Never commit `.env` files or API credentials to GitHub.

### 4. Start the Backend

From the main project directory, run:

```powershell
python -m uvicorn app.main:app --app-dir backend --reload
```

Backend URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 5. Frontend Setup

Open a new terminal and navigate to the frontend directory:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Start the development server:

```powershell
npm run dev
```

Frontend URL:

`http://localhost:5173`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health check |
| POST | `/api/upload` | Upload and process PDF documents |
| POST | `/api/chat` | Submit questions and receive streamed answers |

## Configuration

| Variable | Description | Default |
|---|---|---|
| `OPENAI_API_KEY` | OpenRouter API key | — |
| `CHUNK_SIZE` | Text chunk size | 512 |
| `CHUNK_OVERLAP` | Overlap between chunks | 64 |

## How It Works

1. A user uploads a PDF through the React frontend.
2. The FastAPI backend receives the document.
3. LangChain loads and extracts the PDF content.
4. The extracted text is divided into overlapping chunks.
5. Embeddings are generated through the configured OpenRouter API.
6. The embeddings and document metadata are stored in ChromaDB.
7. The user submits a natural-language question.
8. The RAG pipeline retrieves relevant document chunks using semantic search.
9. Retrieved context is passed to the LLM through OpenRouter.
10. The generated answer and source citations are streamed back to the React interface.

## Future Enhancements

- Support for additional document formats.
- Improved conversational memory.
- Advanced document management and filtering.
- Enhanced citation visualization.
- Retrieval reranking for improved search relevance.
- User authentication and personalized document collections.

