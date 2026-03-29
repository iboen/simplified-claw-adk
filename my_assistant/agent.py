from google.adk.agents.llm_agent import Agent
from my_assistant.tools.bash_tool import bash
from my_assistant.tools.gws_tool import get_calendar_toolset

# Initialize the toolsets
calendar_toolset = get_calendar_toolset()

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='root_agent',
    description="An assistant that can manage your Google Calendar and execute bash commands.",
    instruction=(
        "You are a helpful assistant that can manage Google Calendar events and execute system commands via bash. "
        "Use 'calendar_toolset' for Google Calendar operations and 'bash' for terminal/system tasks."
    ),
    tools=[
        calendar_toolset,
        bash,
    ],
)