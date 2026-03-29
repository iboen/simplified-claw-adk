import pathlib
import subprocess
from google.adk.agents.llm_agent import Agent
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset


def bash(command: str) -> str:
    """Executes a bash command and returns the standard output and error.

    Args:
        command: The bash command to execute.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
        return f"Output:\n{result.stdout}\nErrors:\n{result.stderr}"
    except subprocess.CalledProcessError as e:
        return f"Execution failed with exit code {e.returncode}.\nOutput:\n{e.stdout}\nErrors:\n{e.stderr}"
    except Exception as e:
        return f"An error occurred: {str(e)}"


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