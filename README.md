# Conversation Memory Search Skill

An agentic skill for Claude Code, Antigravity, and other compatible AI coding assistants that indexes and searches past conversation transcripts locally using **ChromaDB**.

This prevents your AI agent from starting from scratch every session by giving it a semantic search interface over all historical chats.

## Installation

### 1. Install Dependencies
Make sure you have `chromadb` installed:
```bash
pip install chromadb
```

### 2. Add the Skill
Copy this folder into your agent's custom skills directory:
- For **Antigravity**: `~/.gemini/config/skills/conversation-memory-search/`
- For **Claude Code**: `~/.config/claude/skills/conversation-memory-search/` (or project-level `.agents/skills/`)

## How it Works
1. **Index**: The agent scans all transcript logs in the agent's database (typically under `~/.gemini/antigravity/brain/` or equivalent) and saves them as vector embeddings in a local ChromaDB store.
2. **Search**: When you ask the agent about past context, it runs a semantic search over your past messages and response history, retrieving the most relevant logs.
