import asyncio
from server.__main__ import mcp

async def main():
    tools = await mcp._tool_manager.list_tools()

    for tool in tools:
        if tool.name == "query_metrics":
            print("Tool:", tool.name)
            print("Schema:", tool.inputSchema)

asyncio.run(main())
