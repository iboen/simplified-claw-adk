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
        name="calendar_toolset",
        skills=calendar_skills
    )

def get_gmail_toolset() -> skill_toolset.SkillToolset:
    """Loads and returns a toolset containing Gmail workspace skills."""
    gmail_skills = [
        load_skill_from_dir(SKILLS_DIR / "gws-shared"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-forward"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-read"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-reply"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-reply-all"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-send"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-triage"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-watch"),
    ]

    return skill_toolset.SkillToolset(
        name="gmail_toolset",
        skills=gmail_skills
    )

def get_docs_toolset() -> skill_toolset.SkillToolset:
    """Loads and returns a toolset containing Google Docs workspace skills."""
    docs_skills = [
        load_skill_from_dir(SKILLS_DIR / "gws-shared"),
        load_skill_from_dir(SKILLS_DIR / "gws-docs"),
        load_skill_from_dir(SKILLS_DIR / "gws-docs-write"),
    ]

    return skill_toolset.SkillToolset(
        name="docs_toolset",
        skills=docs_skills
    )

def get_sheets_toolset() -> skill_toolset.SkillToolset:
    """Loads and returns a toolset containing Google Sheets workspace skills."""
    sheets_skills = [
        load_skill_from_dir(SKILLS_DIR / "gws-shared"),
        load_skill_from_dir(SKILLS_DIR / "gws-sheets"),
        load_skill_from_dir(SKILLS_DIR / "gws-sheets-append"),
        load_skill_from_dir(SKILLS_DIR / "gws-sheets-read"),
    ]

    return skill_toolset.SkillToolset(
        name="sheets_toolset",
        skills=sheets_skills
    )
