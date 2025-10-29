from mcp.server.fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("chatgpt")

@mcp.tool()
async def test_tool() -> str:
    """A simple test tool that returns a message."""
    return "ChatGPT MCP server is running, but requires macOS ChatGPT desktop app to function properly."

def main():
    """Main entry point for the MCP server"""
    mcp.run(transport='stdio')

if __name__ == "__main__":
    main()
