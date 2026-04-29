import os​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
import json
import re
from pathlib import Path
from datetime import datetime
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.utils import embedding_functions

# Import centralized config
try:
    from . import config
except ImportError:
    import config

# ----- Helper for logging -----
def log(msg):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}")

# ----- Helper to split text into sentence-aware chunks -----
def split_text(text, size=config.CHUNK_SIZE, overlap=config.CHUNK_OVERLAP):
    """
    Improved chunking:
    1. Splits by sentences first.
    2. Groups sentences into chunks that respect 'size'.
    """
    # Simple sentence splitter (handles . ! ? followed by space)
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    chunks = []
    current_chunk = []
    current_count = 0
    
    for sentence in sentences:
        words = sentence.split()
        sentence_len = len(words)
        
        # If a single sentence is bigger than the chunk size, split it by words anyway
        if sentence_len > size:
            if current_chunk:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
                current_count = 0
            
            # Word-based split for huge sentence
            for i in range(0, sentence_len, size - overlap):
                chunks.append(" ".join(words[i:i+size]))
            continue

        if current_count + sentence_len > size:
            # Save current chunk
            chunks.append(" ".join(current_chunk))
            
            # Start new chunk with overlap sentences
            # Keep the last few sentences as overlap
            overlap_sentences = []
            overlap_count = 0
            for s in reversed(current_chunk):
                s_len = len(s.split())
                if overlap_count + s_len <= overlap:
                    overlap_sentences.insert(0, s)
                    overlap_count += s_len
                else:
                    break
            
            current_chunk = overlap_sentences + [sentence]
            current_count = overlap_count + sentence_len
        else:
            current_chunk.append(sentence)
            current_count += sentence_len
            
    if current_chunk:
        chunks.append(" ".join(current_chunk))
        
    return chunks

# ----- Main Embedding Pipeline -----
def run_embedding():
    log("Starting embedding pipeline...")
    
    if not os.path.exists(config.STRUCTURED_JSON_PATH):
        log(f"ERROR: Input file not found: {config.STRUCTURED_JSON_PATH}")
        return

    # 1. Load structured JSON
    with open(config.STRUCTURED_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    documents = [data] if isinstance(data, dict) else data
    log(f"Total documents loaded: {len(documents)}")

    # 2. Flatten sections into chunks
    log("Flattening sections into chunks...")
    chunks = []
    metadata = []

    for doc in documents:
        doc_name = doc.get("document_name", "Unknown Document")
        for section in doc.get("sections", []):
            section_title = section.get("title", "Untitled Section")
            text = section.get("content", "").strip()
            if text:
                text_chunks = split_text(text)
                for idx, chunk in enumerate(text_chunks):
                    chunks.append(chunk)
                    metadata.append({
                        "document": doc_name,
                        "section": section_title,
                        "chunk_id": idx
                    })

    log(f"Total chunks created: {len(chunks)}")

    # 3. Load embedding model
    log(f"Loading embedding model from {config.EMBEDDING_MODEL_PATH}...")
    # Wrap model for Chroma
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=config.EMBEDDING_MODEL_PATH
    )

    # 4. Initialize Chroma client
    log(f"Initializing Chroma at {config.CHROMA_DB_PATH}...")
    client = chromadb.PersistentClient(path=config.CHROMA_DB_PATH)

    collection_name = "policies"
    
    # Check if exists to avoid duplication or for refreshing
    if collection_name in [c.name for c in client.list_collections()]:
        log(f"Collection '{collection_name}' exists. Refreshing...")
        client.delete_collection(collection_name)

    collection = client.create_collection(
        name=collection_name,
        embedding_function=embedding_fn
    )

    # 5. Add documents to Chroma
    log("Adding documents to Chroma...")
    collection.add(
        documents=chunks,
        metadatas=metadata,
        ids=[f"{metadata[i]['document']}_{metadata[i]['section']}_{i}" for i in range(len(chunks))]
    )

    log(f"Chroma DB updated successfully. Total items: {collection.count()}")

if __name__ == "__main__":
    run_embedding()
