import pathlib
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

# Define the skills directory, relative to this tool script.
# We go one level up to get to the my_assistant/ folder, then into /skills.
SKILLS_DIR = pathlib.Path(__file__).parent.parent / "skills"

def get_my_skill_toolset() -> skill_toolset.SkillToolset:
    """Loads all Workspace skills into a single consolidated toolset."""
    
    # Define all unique skills to load
    # Proactively including all relevant Workspace skills
    workspace_skills = [
        # Base shared functions
        load_skill_from_dir(SKILLS_DIR / "gws-shared"),
        
        # Calendar
        load_skill_from_dir(SKILLS_DIR / "gws-calendar"),
        load_skill_from_dir(SKILLS_DIR / "gws-calendar-agenda"),
        load_skill_from_dir(SKILLS_DIR / "gws-calendar-insert"),
        
        # Gmail
        load_skill_from_dir(SKILLS_DIR / "gws-gmail"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-forward"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-read"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-reply"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-reply-all"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-send"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-triage"),
        load_skill_from_dir(SKILLS_DIR / "gws-gmail-watch"),
        
        # Docs
        load_skill_from_dir(SKILLS_DIR / "gws-docs"),
        load_skill_from_dir(SKILLS_DIR / "gws-docs-write"),
        
        # Sheets
        load_skill_from_dir(SKILLS_DIR / "gws-sheets"),
        load_skill_from_dir(SKILLS_DIR / "gws-sheets-append"),
        load_skill_from_dir(SKILLS_DIR / "gws-sheets-read"),
    ]

    return skill_toolset.SkillToolset(
        skills=workspace_skills
    )
