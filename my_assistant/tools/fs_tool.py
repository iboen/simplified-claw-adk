import os
import platform
import shutil
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# Define the workspace directory, ensuring it is an absolute path.
WORKSPACE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "workspace")


def _resolve_npx_command() -> str:
    """Return the correct npx executable name for the current platform.

    On Windows, ``npx`` is shipped as a batch script (``npx.cmd``).
    Calling it without ``shell=True`` requires the ``.cmd`` extension.
    """
    if platform.system() == "Windows":
        # Prefer npx.cmd which is always present alongside npm on Windows
        npx_cmd = shutil.which("npx.cmd") or shutil.which("npx")
    else:
        npx_cmd = shutil.which("npx") or "npx"

    if npx_cmd is None:
        raise FileNotFoundError(
            "npx is not installed or not on PATH. "
            "Please install Node.js from https://nodejs.org/"
        )
    return npx_cmd


def get_filesystem_toolset() -> McpToolset:
    """Returns an McpToolset configured for the local filesystem MCP server."""
    
    # Ensure the directory exists
    if not os.path.exists(WORKSPACE_DIR):
        os.makedirs(WORKSPACE_DIR)

    npx = _resolve_npx_command()

    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command=npx,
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
