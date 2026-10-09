# fetch a Parallel task result through the local MCP proxy and write it to a file
import json, sys, urllib.request
URL = "http://127.0.0.1:8765/task/mcp"
HDR = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}

def post(body, sid=None):
    h = dict(HDR)
    if sid: h["Mcp-Session-Id"] = sid
    req = urllib.request.Request(URL, json.dumps(body).encode(), h)
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read().decode()
        sid = r.headers.get("Mcp-Session-Id") or sid
    if raw.lstrip().startswith("event") or "\ndata:" in raw or raw.startswith("data:"):
        raw = "\n".join(l[5:].strip() for l in raw.splitlines() if l.startswith("data:"))
    return (json.loads(raw) if raw.strip() else None), sid

run_id, out = sys.argv[1], sys.argv[2]
_, sid = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "ptask", "version": "1"}}})
post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
res, _ = post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
    "name": "getResultMarkdown", "arguments": {"taskRunOrGroupId": run_id}}}, sid)
text = "".join(c.get("text", "") for c in res["result"]["content"])
open(out, "w").write(text)
print(out, len(text))
