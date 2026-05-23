from pydantic import BaseModel
from typing import Optional, List

class QueryRequest(BaseModel):
    question: str
    filter_type: Optional[str] = None   # Optional manual filter override
    n_results: int = 5

class Citation(BaseModel):
    file_path: str
    start_line: int
    end_line: int
    snippet: str

class QueryResponse(BaseModel):
    answer: str
    citations: List[Citation]
    chunks_retrieved: int
