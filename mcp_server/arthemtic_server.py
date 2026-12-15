from fastmcp import FastMCP

mcp = FastMCP(name="Arthemtic operations mcp server")

@mcp.tool
def add(a, b):
    """add the both numbers together and return"""
    return(a+b)

@mcp.tool
def subtract(a, b):
    """subtract the both numbers together"""
    return(a-b)

@mcp.tool
def multiply(a, b):
    """multiply the both numbers together"""
    return(a*b)

@mcp.tool
def division(a, b):
    """divide the both numbers together"""
    return(a/b)

@mcp.tool
def module(a, b):
    """module the both numbers together"""
    return(a%b)


if __name__ == "main":
    mcp.run()