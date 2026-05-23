import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'backend')))
from services.embedder import setup_gemini, get_query_embedding
from services.generator import analyze_query
from services.retriever import query_db, rerank
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
setup_gemini()

TEST_CASES = [
    { 'q': 'Where is auth middleware applied?', 
      'expected_type': 'middleware', 
      'expected_file': 'middleware/auth.js' },
    { 'q': 'Show the UserSchema definition', 
      'expected_type': 'schema', 
      'expected_file': 'models/User.js' },
]

def run_eval(tc):
    try:
        analysis = analyze_query(tc['q'])
        filter_hint = analysis.get('filter_hint', {})
        query_emb = get_query_embedding(tc['q'])
        raw_chunks = query_db(query_emb, filter_hint, 10)
        ranked_chunks = rerank(raw_chunks)[:5]
        
        for c in ranked_chunks:
            if tc['expected_file'] in c['metadata'].get('file_path', ''):
                return True
        return False
    except Exception as e:
        print(f"Error evaluating {tc['q']}: {e}")
        return False

if __name__ == "__main__":
    correct = sum(1 for tc in TEST_CASES if run_eval(tc))
    print(f'Retrieval precision: {correct}/{len(TEST_CASES)}')
