from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.messages import ToolMessage, HumanMessage
from fastmcp import FastMCP
from dotenv import load_dotenv
import asyncio

load_dotenv()

llm = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature = 0.1
)

servers ={
    "Arthemtic operations mcp server" :{
        "transport" : "stdio",
        "command" : r"\Users\Nitin\AppData\Local\Microsoft\WinGet\Packages\astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe\uv.exe",
        "args" : [
            "run",
            "fastmcp",
            "run",
            r"\Users\Nitin\Desktop\Projects\Mcp_Server\mcp_server\arthemtic_server.py"
        ]
    },
    "Expense Tracker" : {
        "transport" : "stdio",
        "command" : r"\Users\Nitin\AppData\Local\Microsoft\WinGet\Packages\astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe\uv.exe",
        "args" : [
            "run",
            "fastmcp",
            "run",
            r"\Users\Nitin\Desktop\Projects\Mcp_Server\mcp_server\main.py"
        ]
    }
}

async def main():
    client = MultiServerMCPClient(servers)
    tools = await client.get_tools()

    tool_list = {}

    for tool in tools:
        tool_list[tool.name] = tool

    llm_with_tools = llm.bind_tools(tools)

    prompt = "add the expenses for yesterday 500 for travel, what is 500 by 20, and summarise the my expesnes and what is most amount iam spending on ?"

    messages = [HumanMessage(content = prompt)]

    while True:
        response = await llm_with_tools.ainvoke(messages)
        messages.append(response)

        if not response.tool_calls:
            print("\nFinal Answer:")
            print(response.content)
            break
    
    for tool_details in response.tool_calls:

        tool_name = tool_details["name"]
        tool_args = tool_details["args"]
        tool_id = tool_details["id"]

        tool_result = await tool_list[tool_name].ainvoke(tool_args)

        print(tool_result, "\n\n")

        tool_message = ToolMessage(content=tool_result, tool_call_id = tool_id)
        messages.append(tool_message)


if __name__== "__main__":
    asyncio.run(main())