# SpecStream MCP

Use Aser's HTTP MCP client for web search and page reading with the hosted
[SpecStream MCP server](https://specstream.ai/docs/mcp). The example connects to
`https://api.specstream.ai/mcp?tools=search`, which lists `search_web`,
`read_pages`, `list_web_searches` and `get_web_search`. Each search result
carries its source URL.

The server needs an API key, sent as `Authorization: Bearer <key>`. Create a key
at https://specstream.ai and set it in this terminal:

```bash
export SPECSTREAM_API_KEY=...
```

Install Aser as in the [Parallel example](parallel-search.md). No additional MCP
dependency is needed.

Search and read directly, without configuring a language model:

```bash
python examples/agent_specstream_search.py search "Python asyncio TaskGroup documentation"
python examples/agent_specstream_search.py search --fast "Python asyncio TaskGroup documentation"
python examples/agent_specstream_search.py read https://docs.python.org/3/library/asyncio-task.html
```

`--fast` asks `search_web` for the fast tier (`speed: "fast"`).

To let an Aser Agent choose a tool, configure your model credentials as described
in the main README (`MODEL_KEY` and optionally `MODEL_BASE_URL`), then run:

```bash
python examples/agent_specstream_search.py agent "Search for Python TaskGroup documentation and cite a source URL."
```

Use `--model` after `agent` to select another model with tool calling support.

The example uses `MCP(..., header={"Authorization": ...})` with a fixed URL, so
the key is only sent to `api.specstream.ai`. You can pass the returned MCP
instance to your own `Agent(mcp=[...])`. Do not commit your key or `.env` file.
