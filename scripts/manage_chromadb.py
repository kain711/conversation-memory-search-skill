import os
import json
import argparse
from pathlib import Path
import chromadb

# Portably find home directory
HOME_DIR = Path.home()
BRAIN_DIR = HOME_DIR / ".gemini" / "antigravity" / "brain"
DB_DIR = HOME_DIR / ".gemini" / "antigravity" / "knowledge" / "chromadb_store"

def get_chroma_client():
    DB_DIR.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(path=str(DB_DIR))

def index_conversations():
    client = get_chroma_client()
    collection = client.get_or_create_collection("conversations")

    print(f"Scanning brain directory: {BRAIN_DIR}")
    if not BRAIN_DIR.exists():
        print("Brain directory does not exist.")
        return

    indexed_count = 0
    # Walk through brain directory to find transcript files
    for conversation_folder in BRAIN_DIR.iterdir():
        if not conversation_folder.is_dir():
            continue
        
        conv_id = conversation_folder.name
        transcript_path = conversation_folder / ".system_generated" / "logs" / "transcript.jsonl"
        
        if not transcript_path.exists():
            continue
            
        print(f"Indexing conversation: {conv_id}")
        
        try:
            with open(transcript_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                
            current_user_input = ""
            for line in lines:
                try:
                    step = json.loads(line.strip())
                    step_type = step.get("type")
                    step_index = step.get("step_index")
                    
                    if step_type == "USER_INPUT":
                        current_user_input = step.get("content", "")
                    elif step_type == "PLANNER_RESPONSE" and current_user_input:
                        agent_response = step.get("content", "")
                        
                        # Document to index
                        doc_text = f"User: {current_user_input}\nAgent: {agent_response}"
                        doc_id = f"{conv_id}_step_{step_index}"
                        
                        metadata = {
                            "conversation_id": conv_id,
                            "step_index": step_index,
                            "timestamp": step.get("timestamp", "")
                        }
                        
                        collection.upsert(
                            documents=[doc_text],
                            ids=[doc_id],
                            metadatas=[metadata]
                        )
                        indexed_count += 1
                        current_user_input = "" # Reset
                except Exception as e:
                    continue
        except Exception as e:
            print(f"Error reading transcript for {conv_id}: {e}")
            
    print(f"Successfully indexed/updated {indexed_count} conversation steps in ChromaDB.")

def search_conversations(query, limit=5):
    client = get_chroma_client()
    collection = client.get_collection("conversations")
    
    results = collection.query(
        query_texts=[query],
        n_results=limit
    )
    
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Manage conversation context using ChromaDB.")
    parser.add_argument("action", choices=["index", "search"], help="Action to perform")
    parser.add_argument("--query", type=str, help="Search query")
    parser.add_argument("--limit", type=int, default=5, help="Max search results")
    
    args = parser.parse_args()
    
    if args.action == "index":
        index_conversations()
    elif args.action == "search":
        if not args.query:
            print("Please provide a search query with --query")
        else:
            res = search_conversations(args.query, args.limit)
            print(json.dumps(res, indent=2))
