# RAG Chatbot – Frontend

A modern, responsive React-based frontend for a Full-Stack Retrieval-Augmented Generation (RAG) application. It provides an interactive interface for uploading PDF documents and asking questions about their contents through an AI-powered conversational experience.

Built using React and Vite, the frontend communicates with a FastAPI backend to support document uploads, streaming AI responses and source citations.

## Features

- **Interactive User Interface:** Clean and responsive interface for document-based conversations.
- **PDF Upload:** Upload PDF documents through an integrated upload component.
- **AI Chat Interface:** Ask natural-language questions about uploaded documents.
- **Streaming Responses:** Display AI-generated answers progressively as the backend sends response chunks.
- **Source Citations:** Display document names and page references associated with generated answers.
- **API Integration:** Communicate with the FastAPI backend using HTTP requests.
- **Component-Based Architecture:** Separate React components for chat and document uploading.

## Technology Stack

- **React 19** – Frontend library
- **JavaScript (ES6+)** – Application logic
- **Vite** – Development server and build tool
- **HTML5** – Application structure
- **CSS3** – Styling and responsive interface
- **Fetch API** – Backend communication

## Project Structure

```text
frontend/
│
├── public/
│   ├── favicon.svg
│   └── icons.svg
│
├── src/
│   ├── assets/
│   │   ├── hero.png
│   │   ├── react.svg
│   │   └── vite.svg
│   │
│   ├── components/
│   │   ├── ChatWindow.jsx
│   │   └── UploadModal.jsx
│   │
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
│
├── index.html
├── package.json
├── package-lock.json
└── vite.config.js
```

## Installation and Setup

### Prerequisites

- Node.js
- npm
- Running FastAPI backend

### 1. Install Dependencies

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

### 2. Configure Backend URL

The frontend uses the `VITE_API_URL` environment variable to connect to the backend.

For local development, the default backend URL is:

```text
http://localhost:8000
```

For a deployed backend, configure `VITE_API_URL` with the appropriate backend URL.

### 3. Start Development Server

```bash
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

### 4. Build for Production

```bash
npm run build
```

The production build is generated inside the `dist/` directory.

## Backend Integration

The frontend communicates with the FastAPI backend through the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/upload` | Upload PDF documents |
| POST | `/api/chat` | Submit questions and receive streamed answers |

The chat interface processes the backend's NDJSON streaming response to progressively display generated answer text and citations.

## Related Project

This frontend is part of a full-stack RAG application. Refer to the main repository README for backend architecture, AI integration, document processing and complete installation instructions.