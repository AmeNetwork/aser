"""Build and run production web apps with Floo through Aser's MCP client.

Floo gives your agent hosting, Postgres, auth, scheduled jobs and storage,
managed through its remote MCP server (Streamable HTTP). Create an API key
in Floo, then run:

    FLOO_KEY=<your-floo-api-key> python examples/agent_floo_mcp.py

Model credentials (MODEL_KEY) are also needed; see the main README.
Docs: https://getfloo.com/docs/guides/mcp
"""

import os

from aser.agent import Agent
from aser.mcp import MCP

floo_key = os.environ.get("FLOO_KEY", "").strip()
if not floo_key:
    raise SystemExit("Set FLOO_KEY to your Floo API key before running this example.")

floo_mcp = MCP(
    "https://api.getfloo.com/mcp",
    header={"Authorization": f"Bearer {floo_key}"},
)
agent = Agent(
    name="aser agent",
    description="aser agent",
    model="gpt-4.1-mini",
    mcp=[floo_mcp],
)
response = agent.chat("List my Floo apps")
print(response)
