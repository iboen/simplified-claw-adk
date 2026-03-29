from google.adk.agents.llm_agent import Agent
from my_assistant.tools.bash_tool import bash
from my_assistant.tools.fs_tool import get_filesystem_toolset
from my_assistant.tools.gws_tool import (
    get_calendar_toolset,
    get_gmail_toolset,
    get_docs_toolset,
    get_sheets_toolset
)

# Initialize the toolsets
calendar_toolset = get_calendar_toolset()
gmail_toolset = get_gmail_toolset()
docs_toolset = get_docs_toolset()
sheets_toolset = get_sheets_toolset()
fs_toolset = get_filesystem_toolset()

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='root_agent',
    description="A comprehensive assistant capable of managing Google Workspace (Calendar, Gmail, Docs, Sheets), local files, and executing system commands via bash.",
    instruction=(
        "You are a highly capable assistant that can perform a wide range of tasks across Google Workspace, the local file system, and terminal environments. "
        "Use 'calendar_toolset' for scheduling and agendas. "
        "Use 'gmail_toolset' for reading, sending, and managing emails. "
        "Use 'docs_toolset' for document handling and writing. "
        "Use 'sheets_toolset' for spreadsheets and data management. "
        "Use 'fs_toolset' for reading, listing, and managing files in the './my_assistant/workspace' directory. "
        "Use 'bash' for other terminal/system tasks."
    ),
    tools=[
        calendar_toolset,
        gmail_toolset,
        docs_toolset,
        sheets_toolset,
        fs_toolset,
        bash,
    ],
)