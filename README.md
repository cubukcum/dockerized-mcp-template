# Dockerized MCP Template

A simple template for running a Model Context Protocol (MCP) server in Docker using FastMCP and streamable-http transport.

## Prerequisites

- Docker
- Docker Compose

## Quick Start

**Build and run with Docker Compose:**

```bash
docker compose up -d --build
```

The MCP server will be available at `http://localhost:8080`.

**Build and run with Docker:**

```bash
docker build -t template-mcp:v1 .
docker run -p 8080:8080 -e MCP_HOST=0.0.0.0 -e MCP_PORT=8080 template-mcp:v1
```

## Configuration

| Variable    | Default   | Description          |
|------------|-----------|----------------------|
| `MCP_HOST` | `0.0.0.0` | Host to bind the server |
| `MCP_PORT` | `8080`    | Port to expose        |

Override these in `docker-compose.yml` or via `docker run -e`.

## Development

Install dependencies locally with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run python main.py
```

Set `MCP_HOST` and `MCP_PORT` environment variables before running.
