from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Calculator", host="0.0.0.0", port=8000)


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="sse")
