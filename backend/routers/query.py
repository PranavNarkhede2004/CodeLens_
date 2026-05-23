from fastapi import APIRouter
from models.query import QueryRequest, QueryResponse, Citation
from services.embedder import get_query_embedding
from services.retriever import query_db, rerank
from services.generator import analyze_query, generate_answer
import re

router = APIRouter()

def parse_citations(answer: str) -> tuple[str, list[Citation]]:
    pattern = r'\[([^:]+):(\d+)-(\d+)\]'
    citations = []
    
    for match in re.finditer(pattern, answer):
        file_path = match.group(1)
        start_line = int(match.group(2))
        end_line = int(match.group(3))
        citations.append(Citation(
            file_path=file_path,
            start_line=start_line,
            end_line=end_line,
            snippet=""
        ))
        
    return answer, citations

@router.post("/query", response_model=QueryResponse)
async def handle_query(request: QueryRequest):
    analysis = analyze_query(request.question)
    
    filter_hint = {}
    if request.filter_type and request.filter_type != 'All':
        filter_hint['symbol_type'] = request.filter_type
    elif analysis.get('filter_hint'):
        filter_hint = analysis['filter_hint']
        
    query_emb = get_query_embedding(request.question)
    
    raw_chunks = query_db(query_emb, filter_hint, request.n_results * 2)
    ranked_chunks = rerank(raw_chunks)[:request.n_results]
    
    answer_text = generate_answer(request.question, ranked_chunks)
    
    final_answer, citations = parse_citations(answer_text)
    
    return QueryResponse(
        answer=final_answer,
        citations=citations,
        chunks_retrieved=len(ranked_chunks)
    )
