import os
from mcp.server.fastmcp import FastMCP


# Host and port are configured via environment variables so the same image
# can be reused across different deployment environments (local, staging, prod).
MCP_HOST = os.getenv("MCP_HOST")
MCP_PORT = int(os.getenv("MCP_PORT"))


mcp = FastMCP("Template MCP", host=MCP_HOST, port=MCP_PORT)


@mcp.tool()
def example_tool(name: str) -> str:
    """Minimal example tool – replace or extend with your own tools."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(f"Template MCP is running on {MCP_HOST}:{MCP_PORT}")
    # streamable-http allows the server to run behind a reverse proxy / Docker network
    mcp.run(transport="streamable-http")
