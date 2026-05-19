"""
Demonstrates using the MCP filesystem server from Python code.
The MCP server is started as a subprocess and communicated via stdio (JSON-RPC).

Note: In normal Claude Code usage the MCP server is started automatically by the harness.
This script shows how to call MCP tools programmatically.

Run: python3 examples/mcp_filesystem_demo.py
"""
import subprocess
import json
import sys
import os

MCP_ALLOWED_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def send_request(proc, method: str, params: dict, req_id: int) -> dict:
    payload = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params}
    line = json.dumps(payload) + "\n"
    proc.stdin.write(line.encode())
    proc.stdin.flush()
    response_line = proc.stdout.readline()
    return json.loads(response_line)


def demo_mcp_filesystem():
    print("Starting MCP filesystem server...")
    try:
        proc = subprocess.Popen(
            ["npx", "-y", "@modelcontextprotocol/server-filesystem", MCP_ALLOWED_PATH],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
    except FileNotFoundError:
        print("ERROR: npx not found. Install Node.js to run this demo.")
        return

    try:
        # Initialize
        init_resp = send_request(proc, "initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "demo", "version": "1.0"}
        }, req_id=1)
        print(f"MCP server initialized: {init_resp.get('result', {}).get('serverInfo', {})}")

        # List tools available
        tools_resp = send_request(proc, "tools/list", {}, req_id=2)
        tools = [t["name"] for t in tools_resp.get("result", {}).get("tools", [])]
        print(f"Available MCP tools: {tools}")

        # Read CLAUDE.md via MCP
        read_resp = send_request(proc, "tools/call", {
            "name": "read_file",
            "arguments": {"path": os.path.join(MCP_ALLOWED_PATH, "CLAUDE.md")}
        }, req_id=3)
        content = read_resp.get("result", {}).get("content", [{}])[0].get("text", "")
        print(f"\nCLAUDE.md first line via MCP: {content.splitlines()[0]}")

        # List directory via MCP
        list_resp = send_request(proc, "tools/call", {
            "name": "list_directory",
            "arguments": {"path": MCP_ALLOWED_PATH}
        }, req_id=4)
        entries = list_resp.get("result", {}).get("content", [{}])[0].get("text", "")
        print(f"\nProject root listing via MCP:\n{entries}")

    finally:
        proc.terminate()
        print("\nMCP server stopped.")


if __name__ == "__main__":
    demo_mcp_filesystem()
