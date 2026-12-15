from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from fastmcp import FastMCP
from dotenv import load_dotenv
import asyncio

load_dotenv()

llm = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature = 0.1
)

