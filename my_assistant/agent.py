import pathlib
from google.adk.agents.llm_agent import Agent
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset


# Load Google Calendar skills
skills_dir = pathlib.Path(__file__).parent / "skills"
calendar_skills = [
    load_skill_from_dir(skills_dir / "gws-shared"),
    load_skill_from_dir(skills_dir / "gws-calendar"),
    load_skill_from_dir(skills_dir / "gws-calendar-agenda"),
    load_skill_from_dir(skills_dir / "gws-calendar-insert"),
]

# Create a SkillToolset for calendar operations
calendar_toolset = skill_toolset.SkillToolset(
    skills=calendar_skills
)

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='root_agent',
    description="An assistant that can manage your Google Calendar",
    instruction=(
        "You are a helpful assistant that can manage Google Calendar events. "
        "Use the provided calendar skills to manage agendas and events."
    ),
    tools=[
        calendar_toolset,
    ],
)