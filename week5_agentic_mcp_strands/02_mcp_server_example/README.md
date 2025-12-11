# 02 – Minimal MCP-style Server Example

This is NOT a full MCP implementation, but a simplified pattern showing how you might expose tools (like `get_time`) to an LLM or external orchestrator.

Run:

```bash
python server.py list-tools
python server.py call-tool get_time
```