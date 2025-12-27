from fastmcp import FastMCP

mcp = FastMCP(name='Demo Server')

@mcp.tool
def sum(a: int,b: int):
    """Add two number"""
    result = a + b
    return result

if __name__ == "__main__":
    mcp.run(transport= "http", host= "0.0.0.0", port=8000)