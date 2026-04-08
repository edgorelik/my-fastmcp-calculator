import asyncio
from mcp import ClientSession
from mcp.client.sse import sse_client

SERVER_URL = "http://localhost:8000/sse"


async def main():
    async with sse_client(SERVER_URL) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool("add", arguments={"a": 5, "b": 3})
            print(f"5 + 3 = {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())
