from fastmcp import FastMCP
from tools.search import search_notes
from tools.summarize import summarize_url
from tools.tasks import create_task, list_tasks

mcp = FastMCP("productivity-server")

mcp.tool()(search_notes)
mcp.tool()(summarize_url)
mcp.tool()(create_task)
mcp.tool()(list_tasks)

if __name__ == "__main__":
    mcp.run()
