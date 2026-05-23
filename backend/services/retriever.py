import chromadb
import os

persist_directory = os.getenv("CHROMA_PERSIST_PATH", "./chroma_db")
chroma_client = chromadb.PersistentClient(path=persist_directory)
collection = chroma_client.get_or_create_collection(name="mern_codebase")

def add_chunks_to_db(chunks: list[dict], embeddings: list[list[float]]):
    ids = []
    documents = []
    metadatas = []
    
    for i, chunk in enumerate(chunks):
        chunk_id = f"{chunk['file_path']}_{chunk.get('start_line', 0)}_{chunk.get('end_line', 0)}_{i}"
        ids.append(chunk_id)
        documents.append(chunk['text'])
        
        metadata = {
            'file_path': chunk.get('file_path', ''),
            'symbol_name': chunk.get('symbol_name', 'anonymous'),
            'symbol_type': chunk.get('symbol_type', 'function'),
            'method': chunk.get('method', '') or '',
            'path': chunk.get('path', '') or '',
            'start_line': chunk.get('start_line', 0),
            'end_line': chunk.get('end_line', 0),
            'language': chunk.get('language', 'javascript'),
            'is_definition': chunk.get('is_definition', True)
        }
        metadatas.append(metadata)

    if ids:
        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

def query_db(query_embedding: list[float], filter_hint: dict = None, n_results: int = 10) -> list[dict]:
    where_clause = None
    if filter_hint and 'symbol_type' in filter_hint:
        where_clause = { 'symbol_type': { '$eq': filter_hint['symbol_type'] } }
        
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where=where_clause,
        include=['documents', 'metadatas', 'distances']
    )
    
    chunks = []
    if results['ids'] and len(results['ids'][0]) > 0:
        for i in range(len(results['ids'][0])):
            chunks.append({
                'id': results['ids'][0][i],
                'text': results['documents'][0][i],
                'metadata': results['metadatas'][0][i],
                'distance': results['distances'][0][i]
            })
    return chunks

def rerank(chunks: list[dict]) -> list[dict]:
    return sorted(chunks, key=lambda c: (
        0 if c['metadata'].get('is_definition', False) else 1,
        c['distance']
    ))

def clear_collection():
    global collection
    chroma_client.delete_collection("mern_codebase")
    collection = chroma_client.get_or_create_collection(name="mern_codebase")
