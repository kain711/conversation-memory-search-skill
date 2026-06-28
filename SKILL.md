---
name: conversation-memory-search
description: Index and search past conversations using ChromaDB to retrieve historical context.
---

# Conversation Memory Search Skill

Use this skill when you need to query past conversations to find context, decisions, code patterns, or topics discussed in other sessions.

## Setup Requirements
This skill requires the `chromadb` Python package:
```bash
pip install chromadb
```

## Commands

### 1. Index Conversations
Run the indexing script (located in the skill's `scripts/` directory) to read local transcripts and update the local database:
```bash
python scripts/manage_chromadb.py index
```

### 2. Search Conversations
To retrieve context about a specific topic (e.g. "markitdown installation"):
```bash
python scripts/manage_chromadb.py search --query "your query here"
```

## When to use
- If the user references a previous chat or configuration that isn't in your current context window.
- If you need to check past coding decisions or instructions given by the user in other conversations.
