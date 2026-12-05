"""Web search and page reading with SpecStream through Aser's HTTP MCP client.

See specstream-search.md for installation and command examples.
"""

import argparse
import os

from aser.mcp import MCP

# Fixed hosted address: never forward the key to a user-supplied URL.
SPECSTREAM_MCP_URL = "https://api.specstream.ai/mcp?tools=search"


def create_mcp(api_key):
    return MCP(
        SPECSTREAM_MCP_URL,
        header={"Authorization": f"Bearer {api_key}"},
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="Search without a model")
    search.add_argument("query")
    search.add_argument("--fast", action="store_true", help="Use the fast search tier")
    read = commands.add_parser("read", help="Read a page without a model")
    read.add_argument("url")
    agent = commands.add_parser("agent", help="Let an Aser Agent choose an MCP tool")
    agent.add_argument("prompt")
    agent.add_argument("--model", default="gpt-4.1-mini")
    args = parser.parse_args()
    api_key = os.environ.get("SPECSTREAM_API_KEY")
    if not api_key:
        parser.error("Set SPECSTREAM_API_KEY to your SpecStream API key")
    mcp = create_mcp(api_key)

    if args.command == "agent":
        from aser.agent import Agent

        agent = Agent(
            name="specstream search agent",
            description="Use search_web or read_pages for current information. Cite source URLs.",
            model=args.model,
            mcp=[mcp],
        )
        print(agent.chat(args.prompt))
        return

    if args.command == "search":
        arguments = {"q": args.query}
        if args.fast:
            arguments["speed"] = "fast"
        result = mcp.call_tool("search_web", arguments)
    else:
        result = mcp.call_tool("read_pages", {"urls": [args.url]})

    for content in result.content:
        if content.type == "text":
            print(content.text)


if __name__ == "__main__":
    main()
