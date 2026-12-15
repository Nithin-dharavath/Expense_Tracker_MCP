# MCP Server — Expense Tracker & Arithmetic Tools

A small Python project demonstrating [Model Context Protocol (MCP)](https://modelcontextprotocol.io) servers built with [FastMCP](https://gofastmcp.com), plus a LangChain + Groq client that connects to them and calls their tools via an LLM.

## Project Structure

```
Mcp_Server/
├── mcp_server/
│   ├── main.py              # "Expense Tracker" MCP server (SQLite-backed)
│   └── arthemtic_server.py  # "Arithmetic operations" MCP server
├── client_server/
│   └── client_main.py       # LangChain agent client using Groq + MCP adapters
├── expenses.db              # Local SQLite database (optional)
├── .env                     # Environment variables (GROQ_API_KEY, optional DB_PATH)
└── pyproject.toml
```

## MCP Servers

### Expense Tracker (`mcp_server/main.py`)

Stores expenses in a SQLite database. The database path is taken from the `DB_PATH` environment variable, defaulting to a temporary directory (`<temp>/expenses.db`). The `expenses` table is created automatically on startup.

**Tools**

| Tool | Signature | Description |
|------|-----------|-------------|
| `add_expense` | `add_expense(date, amount, category, subcategory="", note="")` | Insert an expense and return `{ "status": "ok", "id": <row id> }`. |
| `list_expenses` | `list_expenses(start_date, end_date)` | List expenses whose `date` falls between `start_date` and `end_date` (inclusive), ordered by id. |
| `summarise_expense` | `summarise_expense(start_date, end_date, category=None)` | Sum expenses by category in the date range, optionally filtered to one category. |

**Resources**

- `info://server` — returns JSON metadata about the server (name, version, description).

### Arithmetic Server (`mcp_server/arthemtic_server.py`)

**Tools**

| Tool | Signature | Description |
|------|-----------|-------------|
| `add` | `add(a, b)` | Returns `a + b`. |
| `subtract` | `subtract(a, b)` | Returns `a - b`. |
| `multiply` | `multiply(a, b)` | Returns `a * b`. |
| `division` | `division(a, b)` | Returns `a / b`. |
| `module` | `module(a, b)` | Returns `a % b`. |

## Requirements

- Python `>= 3.14`
- [uv](https://docs.astral.sh/uv/) (recommended for dependency management and running the servers)

Dependencies declared in `pyproject.toml`:

- `fastmcp`
- `langchain`
- `langchain-groq`
- `langchain-mcp-adapters`

Install with:

```bash
uv sync
```

## Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
# Optional: override the SQLite database location
# DB_PATH=expenses.db
```

## Usage

### Run a server directly

```bash
uv run fastmcp run mcp_server/main.py
```

or

```bash
uv run fastmcp run mcp_server/arthemtic_server.py
```

Either script can also be executed with `uv run mcp_server/main.py` / `uv run mcp_server/arthemtic_server.py`.

### Run the client

```bash
uv run client_server/client_main.py
```

The client:

1. Loads environment variables from `.env`.
2. Connects to both MCP servers over `stdio` using `MultiServerMCPClient`.
3. Binds the discovered MCP tools to the Groq model (`openai/gpt-oss-20b`).
4. Sends a prompt, executes any requested tool calls, and prints the final answer.

> **Note:** `client_server/client_main.py` currently uses hard-coded Windows paths for `uv.exe` and the server script paths. Update the `servers` dictionary in that file if your `uv` installation or project location differs.
