#!/usr/bin/env python3
"""Call SolNook's remote Streamable HTTP MCP server (20 free calls/day, no API key required)."""
import json
import urllib.request

MCP_URL = "https://sol.ainook.app/mcp"

def mcp_call(tool_name, arguments):
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }).encode()
    req = urllib.request.Request(
        MCP_URL,
        data=payload,
        headers={"Content-Type": "application/json", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())

if __name__ == "__main__":
    res = mcp_call("list_recent_clean_launches", {"limit": 3, "clean_only": True})
    print(json.dumps(res, indent=2))
