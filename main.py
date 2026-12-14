from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Serversss")

@mcp.tool
def add_numbers(a,b):
    return a+b

@mcp.tool
def random_number(min,max):
    return random.randint(min,max)


@mcp.resource("server://info")
def server_info():
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic mcp server with math tools",
        "author": "Chinmai"
    }
    
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    