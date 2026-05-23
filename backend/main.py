import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import query, ingest
from services.embedder import setup_gemini
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

app = FastAPI(title="MERN Codebase Q&A Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173'],
    allow_methods=['*'], 
    allow_headers=['*']
)

# Initialize Gemini
setup_gemini()

app.include_router(query.router)
app.include_router(ingest.router)

@app.get("/status")
async def get_status():
    from services.retriever import collection
    try:
        count = collection.count()
    except Exception:
        count = 0
    return {"status": "ok", "chunks_count": count}

@app.delete("/collection")
async def delete_collection():
    from services.retriever import clear_collection
    clear_collection()
    return {"status": "Collection cleared"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
