# MERN Codebase QA

This repository contains a sample RAG (retrieval-augmented generation) project with a React frontend and a Python backend.

## Structure

- `backend/` - Python FastAPI backend with ingestion, retrieval, embedding, and generation services.
- `frontend/` - Vite + React frontend for querying the QA system.
- `scripts/` - Utility scripts for repository ingestion and evaluation.

## Setup

1. Install backend dependencies:
   ```powershell
   cd backend
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Install frontend dependencies:
   ```powershell
   cd ..\frontend
   npm install
   ```

## Run

- Start backend:
  ```powershell
  cd backend
  .\.venv\Scripts\Activate.ps1
  python main.py
  ```

- Start frontend:
  ```powershell
  cd frontend
  npm run dev
  ```

## Notes

- `backend/chroma_db/` contains local ChromaDB files.
- `frontend/src/` contains React components and API logic.
- `.gitignore` is configured to exclude generated files, environment files, and local database artifacts.
