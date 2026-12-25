
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def get_server_parameters():
    """Configure the MCP server process."""

    return StdioServerParameters(
        command=sys.executable,
        args=["-m", "server"],
        cwd=str(PROJECT_ROOT),
    )


async def discover_mcp_tools():
    """Connect to MCP server and discover tools dynamically."""

    server_parameters = get_server_parameters()

    async with stdio_client(server_parameters) as (
        read_stream,
        write_stream,
    ):
        async with ClientSession(
            read_stream,
            write_stream
        ) as session:

            await session.initialize()

            result = await session.list_tools()

            discovered_tools = []

            for tool in result.tools:
                discovered_tools.append({
                    "name": tool.name,
                    "description": tool.description or "",
                    "input_schema": tool.input_schema,
                })

            return discovered_tools


def get_tools():
    """Synchronous entry point for MCP tool discovery."""

    return asyncio.run(discover_mcp_tools())


if __name__ == "__main__":

    tools = get_tools()

    print("\nMCP SERVER CONNECTION SUCCESSFUL")
    print("=" * 45)

    print(f"Total discovered tools: {len(tools)}")

    for tool in tools:
        print(f"- {tool['name']}")

    print("=" * 45)
