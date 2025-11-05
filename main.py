from mcp.server.fastmcp import FastMCP

# This creates the 'mcp' object
mcp = FastMCP("calculator")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Remove or comment out the if __name__ block
# if __name__ == "__main__":
#     mcp.run()