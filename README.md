# Custom MCP Client Server Demo

A minimal Python MCP project demonstrating a local MCP server with custom tools and an OpenAI-powered client.

## What it does

- Starts a local MCP server in `custom_mcp_server2.py`
- Exposes tool functions like `greeting` and `usd_to_pkr`
- Uses `mcp_client.py` to connect via stdio, list available tools, and call them through OpenAI tool selection

## Setup

1. Install dependencies from `pyproject.toml`.
   If you use `uv`, run:
   ```bash
   uv install
   ```
   Or install packages manually:
   ```bash
   pip install httpx mcp[cli] openai python-dotenv
   ```

2. Add environment variables in a `.env` file if needed (for example `OPENAI_API_KEY`).

## Run

1. Start the MCP client:
   ```bash
   python mcp_client.py
   ```

2. The client will launch the server, initialize the session, and execute tool calls returned by OpenAI.

## Notes

- `custom_mcp_server2.py` is the server entrypoint
- `mcp_client.py` starts the client and forwards tool calls to the server
- `pyproject.toml` defines project dependencies and Python version requirements
