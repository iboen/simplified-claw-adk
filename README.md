# BWAI-2026 Project

This project uses [uv](https://github.com/astral-sh/uv) for dependency management and the Google ADK for building AI agents.

## Getting Started

### 1. Synchronize Dependencies
To ensure your local environment matches the `pyproject.toml` and `uv.lock`, run:

```bash
uv sync
```

This will automatically create a `.venv` (if it doesn't exist) and install all necessary packages.

### 2. Run the Application (Web UI)
To start the ADK Web Server and access the developer interface, run:

```bash
uv run adk web --port 8000
```

Once started, you can access the UI at [http://127.0.0.1:8000](http://127.0.0.1:8000).

### 3. Run the Agent (CLI Mode)
To interact with your agent via the command line, run:

```bash
uv run adk run my_assistant
```

### 4. Skills Setup
This project uses centralized skills. To make them available to your assistant, symlink them:

```bash
ln -s ../.agents/skills my_assistant/skills
```

*Note: `my_assistant/skills/` is ignored in Git as it points to your local `.agents` folder.*

## Project Structure
- `my_assistant/`: Contains the agent logic and configuration.
- `.agents/skills/`: Source directory for reusable Google Workspace skills.
- `pyproject.toml`: Dependency definitions.
- `uv.lock`: Locked dependency versions.
