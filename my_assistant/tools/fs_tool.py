import os
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# Define the workspace directory, ensuring it is an absolute path.
WORKSPACE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "workspace")

def get_filesystem_toolset() -> McpToolset:
    """Returns an McpToolset configured for the local filesystem MCP server."""
    
    # Ensure the directory exists
    if not os.path.exists(WORKSPACE_DIR):
        os.makedirs(WORKSPACE_DIR)

    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command='npx',
                args=[
                    "-y",
                    "@modelcontextprotocol/server-filesystem",
                    os.path.abspath(WORKSPACE_DIR)
                ],
            ),
        ),
        # You can optionally filter tools for security
        # tool_filter=['list_directory', 'read_file', 'write_file']
    )
