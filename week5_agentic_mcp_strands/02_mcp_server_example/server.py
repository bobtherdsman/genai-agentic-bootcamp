import typer
from datetime import datetime

app = typer.Typer(help="Minimal MCP-style tool server example.")

@app.command()
def list_tools():
    """List available tools."""
    tools = [
        {"name": "get_time", "description": "Return current UTC time."},
    ]
    for t in tools:
        typer.echo(f"{t['name']}: {t['description']}")

@app.command()
def call_tool(name: str):
    """Call a tool by name."""
    if name == "get_time":
        typer.echo(datetime.utcnow().isoformat() + "Z")
    else:
        typer.echo(f"Unknown tool: {name}")

if __name__ == "__main__":
    app()