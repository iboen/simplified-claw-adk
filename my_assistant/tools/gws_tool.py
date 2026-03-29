import pathlib
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

# Define the skills directory, relative to this tool script.
# We go one level up to get to the my_assistant/ folder, then into /skills.
SKILLS_DIR = pathlib.Path(__file__).parent.parent / "skills"

def get_calendar_toolset() -> skill_toolset.SkillToolset:
    """Loads and returns a toolset containing Google Calendar workspace skills."""
    calendar_skills = [
        load_skill_from_dir(SKILLS_DIR / "gws-shared"),
        load_skill_from_dir(SKILLS_DIR / "gws-calendar"),
        load_skill_from_dir(SKILLS_DIR / "gws-calendar-agenda"),
        load_skill_from_dir(SKILLS_DIR / "gws-calendar-insert"),
    ]

    return skill_toolset.SkillToolset(
        skills=calendar_skills
    )
