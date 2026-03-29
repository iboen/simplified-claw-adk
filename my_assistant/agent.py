from google.adk.agents.llm_agent import Agent
from my_assistant.tools.bash_tool import bash
from my_assistant.tools.fs_tool import get_filesystem_toolset
from my_assistant.tools.fs_tool import get_filesystem_toolset
from my_assistant.tools.gws_tool import get_my_skill_toolset

# Initialize the toolsets
my_skill_toolset = get_my_skill_toolset()
fs_toolset = get_filesystem_toolset()

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='root_agent',
    description="A comprehensive assistant capable of managing Google Workspace (Calendar, Gmail, Docs, Sheets), local files, and executing system commands via bash.",
    instruction=(
        "You are a highly capable assistant that can perform a wide range of tasks across Google Workspace, the local file system, and terminal environments. "
        "IMPORTANT: For all coding, editing, and file creation tasks, you MUST prioritize using the 'fs_toolset' and ensure all project files are kept within the './my_assistant/workspace' directory. "
        "Do not create or modify files outside of this workspace unless explicitly requested by the user. "
        "Use 'my_skill_toolset' for all Google Workspace related tasks including Calendar, Gmail, Docs, and Sheets. "
        "Use 'fs_toolset' for reading, listing, and managing files in the './my_assistant/workspace' directory. "
        "Use 'bash' for other terminal/system tasks."
    ),
    tools=[
        my_skill_toolset,
        fs_toolset,
        bash,
    ],
)