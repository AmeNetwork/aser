import importlib.util
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "agent_specstream_search.py"
spec = importlib.util.spec_from_file_location("agent_specstream_search", EXAMPLE)
example = importlib.util.module_from_spec(spec)
spec.loader.exec_module(example)


class FakeClient:
    def __init__(self, transport):
        self.transport = transport

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        pass


class SpecStreamExampleTests(unittest.TestCase):
    def test_key_is_sent_as_bearer_header_to_fixed_url(self):
        with patch("aser.mcp.StreamableHttpTransport") as transport:
            with patch("aser.mcp.Client", FakeClient):
                example.create_mcp("test-key")
        transport.assert_called_once_with(
            "https://api.specstream.ai/mcp?tools=search",
            headers={"Authorization": "Bearer test-key"},
            auth=None,
        )

    def test_missing_key_stops_before_connecting(self):
        argv = ["agent_specstream_search.py", "search", "query"]
        with patch.dict(os.environ, {}, clear=True), patch.object(sys, "argv", argv):
            with patch.object(example, "create_mcp") as create_mcp:
                with self.assertRaises(SystemExit):
                    example.main()
        create_mcp.assert_not_called()

    def test_search_calls_search_web(self):
        mcp = MagicMock()
        mcp.call_tool.return_value.content = []
        argv = ["agent_specstream_search.py", "search", "--fast", "query"]
        env = {"SPECSTREAM_API_KEY": "test-key"}
        with patch.dict(os.environ, env), patch.object(sys, "argv", argv):
            with patch.object(example, "create_mcp", return_value=mcp) as create_mcp:
                example.main()
        create_mcp.assert_called_once_with("test-key")
        mcp.call_tool.assert_called_once_with("search_web", {"q": "query", "speed": "fast"})

    def test_read_calls_read_pages(self):
        mcp = MagicMock()
        mcp.call_tool.return_value.content = []
        argv = ["agent_specstream_search.py", "read", "https://example.com"]
        env = {"SPECSTREAM_API_KEY": "test-key"}
        with patch.dict(os.environ, env), patch.object(sys, "argv", argv):
            with patch.object(example, "create_mcp", return_value=mcp):
                example.main()
        mcp.call_tool.assert_called_once_with("read_pages", {"urls": ["https://example.com"]})


if __name__ == "__main__":
    unittest.main()
