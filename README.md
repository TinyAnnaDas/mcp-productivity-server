# MCP Productivity Server

A standalone MCP server built with FastMCP that exposes async tools for semantic note search, URL summarization, and task management.

## Tools

| Tool | Description |
|------|-------------|
| `search_notes(query, top_k)` | Semantic search over local markdown notes using FAISS |
| `summarize_url(url)` | Fetch a URL and return a Claude-generated summary |
| `create_task(title, description)` | Persist a new task to local JSON store |
| `list_tasks(status)` | List tasks filtered by status (`pending`, `done`, `all`) |

## Setup

```bash
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env

pip install -r requirements.txt
python server.py
```

## Docker

```bash
docker build -t mcp-productivity-server .
docker run -e ANTHROPIC_API_KEY=your_key mcp-productivity-server
```

## Notes

- Place markdown files in `data/notes/` for the search tool to index them.
- Tasks are stored in `data/tasks.json`.
- The embedding function in `tools/search.py` is a placeholder — swap it with a real embedding model (sentence-transformers, OpenAI embeddings, etc.) for production use.
