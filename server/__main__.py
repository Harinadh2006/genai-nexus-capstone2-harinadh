from mcp.server import MCPServer

from server.backend_tools import (
    register_backend_tools,
    register_backend_resources,
    register_backend_prompts,
)

mcp = MCPServer(
    name="Veldra Incident Response Server",
    version="1.0.0",
    instructions=(
        "MCP server for investigating Veldra production incidents. "
        "Follow incident severity and production change policies. "
        "Never perform production changes without authorization, "
        "incident lead approval, and change-freeze checks."
    ),
)

# Register backend tools
register_backend_tools(mcp)

# Register policy and runbook resources
register_backend_resources(mcp)

# Register incident investigation prompt
register_backend_prompts(mcp)


async def main():
    await mcp.run_stdio_async()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())