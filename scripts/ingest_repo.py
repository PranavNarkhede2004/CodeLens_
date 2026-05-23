import os
import shutil
import tempfile
import stat
import subprocess
import zipfile
from services.chunker import chunk_file, SUPPORTED_EXTENSIONS, SKIP_DIRS
from services.tagger import tag_chunk
from services.embedder import get_embedding
from services.retriever import add_chunks_to_db, clear_collection

def _process_directory(directory: str) -> dict:
    all_chunks = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for file in files:
            ext = os.path.splitext(file)[1]
            if ext in SUPPORTED_EXTENSIONS:
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        source_code = f.read()
                    
                    chunks = chunk_file(file_path, source_code, ext)
                    
                    for c in chunks:
                        tag_chunk(c, source_code, file_path, ext)
                        all_chunks.append(c)
                except Exception as e:
                    print(f"Failed to process {file_path}: {e}")

    print(f"Found {len(all_chunks)} chunks. Embedding and storing...")
    from services.embedder import get_embeddings_batch
    import time
    
    batch_size = 100
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i+batch_size]
        while True:
            try:
                texts = [c['text'] for c in batch]
                embeddings = get_embeddings_batch(texts)
                for c, emb in zip(batch, embeddings):
                    c['embedding'] = emb
                add_chunks_to_db(batch, embeddings)
                break
            except Exception as e:
                err_str = str(e)
                if '429' in err_str or 'RESOURCE_EXHAUSTED' in err_str:
                    print("Rate limit hit, waiting 40 seconds before retrying...")
                    time.sleep(40)
                else:
                    print(f"Embedding batch failed: {e}")
                    raise Exception(f"API Error during embedding: {str(e)}")
        
    return {"total_chunks": len(all_chunks)}

def _cleanup_temp_dir(temp_dir: str):
    def remove_readonly(func, path, exc_info):
        os.chmod(path, stat.S_IWRITE)
        func(path)
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir, onerror=remove_readonly)

def ingest_repository(repo_url: str):
    print(f"Cloning {repo_url}...")
    temp_dir = tempfile.mkdtemp()
    try:
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo_url, temp_dir],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"Native git clone failed: {result.stderr}")
            
        return _process_directory(temp_dir)
    finally:
        _cleanup_temp_dir(temp_dir)

def ingest_zip(zip_path: str):
    print(f"Extracting zip file...")
    temp_dir = tempfile.mkdtemp()
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)
        return _process_directory(temp_dir)
    finally:
        _cleanup_temp_dir(temp_dir)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("repo_url")
    args = parser.parse_args()
    
    from services.embedder import setup_gemini
    from dotenv import load_dotenv
    
    load_dotenv()
    setup_gemini()
    clear_collection()
    
    res = ingest_repository(args.repo_url)
    print(f"Ingestion complete! Total chunks embedded: {res['total_chunks']}")
