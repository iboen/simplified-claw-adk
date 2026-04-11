# BWAI-2026 Project

This project uses [uv](https://github.com/astral-sh/uv) for dependency management and the Google ADK for building AI agents.

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| [Python](https://www.python.org/downloads/) | 3.10+ | Ensure `python` is on your PATH |
| [Node.js](https://nodejs.org/) | 18+ | Required for the filesystem MCP server (`npx`) |
| [uv](https://github.com/astral-sh/uv) | latest | Python package & project manager |
| [Git](https://git-scm.com/downloads) | latest | **Windows users:** install [Git for Windows](https://gitforwindows.org/) to get a bundled Bash shell |

## Getting Started

### 1. Synchronize Dependencies

To ensure your local environment matches the `pyproject.toml` and `uv.lock`, run:

```bash
uv sync
```

This will automatically create a `.venv` (if it doesn't exist) and install all necessary packages.

### 2. Skills Setup

This project uses centralized skills. To make them available to your assistant, create a symlink:

<details>
<summary><strong>macOS / Linux</strong></summary>

```bash
ln -s ../.agents/skills my_assistant/skills
```

</details>

<details>
<summary><strong>Windows (Command Prompt — run as Administrator)</strong></summary>

```cmd
mklink /D my_assistant\skills ..\..agents\skills
```

> **Note:** Creating symlinks on Windows requires either **Administrator privileges** or [Developer Mode](https://learn.microsoft.com/en-us/windows/apps/get-started/enable-your-device-for-development) to be enabled.

</details>

<details>
<summary><strong>Windows (PowerShell — run as Administrator)</strong></summary>

```powershell
New-Item -ItemType SymbolicLink -Path "my_assistant\skills" -Target "..\.agents\skills"
```

</details>

*Note: `my_assistant/skills/` is ignored in Git as it points to your local `.agents` folder.*

### 3. Environment Setup

Copy the example environment file and add your API key:

<details>
<summary><strong>macOS / Linux</strong></summary>

```bash
cp my_assistant/.env.example my_assistant/.env
```

</details>

<details>
<summary><strong>Windows (Command Prompt)</strong></summary>

```cmd
copy my_assistant\.env.example my_assistant\.env
```

</details>

Then edit `my_assistant/.env` and set your `GOOGLE_API_KEY`.

### 4. Run the Application (Web UI)

To start the ADK Web Server and access the developer interface, run:

```bash
uv run adk web --port 8000
```

Once started, you can access the UI at [http://127.0.0.1:8000](http://127.0.0.1:8000).

### 5. Run the Agent (CLI Mode)

To interact with your agent via the command line, run:

```bash
uv run adk run my_assistant
```

## Platform Notes

### Windows

- **Shell commands:** The `bash` tool automatically detects your OS. If [Git for Windows](https://gitforwindows.org/) is installed, commands execute via Git Bash for full Unix compatibility. Otherwise, they fall back to `cmd.exe`.
- **npx:** The filesystem tool resolves `npx.cmd` automatically on Windows. Ensure Node.js is installed and on your PATH.
- **Quoting:** When passing JSON strings in shell commands, Windows `cmd.exe` does not support single quotes. Use escaped double quotes instead:
  ```cmd
  REM macOS / Linux
  gws drive files list --params '{"pageSize": 5}'

  REM Windows (cmd.exe)
  gws drive files list --params "{\"pageSize\": 5}"
  ```
- **Symlinks:** Require Administrator privileges or Developer Mode. See Step 2 above.

### macOS / Linux

No special configuration required — all tools work out of the box.

## Project Structure

| Path | Description |
|---|---|
| `my_assistant/` | Contains the agent logic, tools, and configuration |
| `my_assistant/tools/` | Shell (`bash`), filesystem (`fs`), and Google Workspace (`gws`) tool wrappers |
| `my_assistant/workspace/` | Working directory for agent-created files |
| `.agents/skills/` | Source directory for reusable Google Workspace skills |
| `pyproject.toml` | Dependency definitions |
| `uv.lock` | Locked dependency versions |

## Troubleshooting

| Problem | Solution |
|---|---|
| `npx: command not found` | Install [Node.js](https://nodejs.org/) (v18+) and ensure it's on your PATH |
| `bash: command not found` (Windows) | Install [Git for Windows](https://gitforwindows.org/) which bundles Git Bash |
| Symlink permission error (Windows) | Run your terminal as **Administrator** or enable [Developer Mode](https://learn.microsoft.com/en-us/windows/apps/get-started/enable-your-device-for-development) |
| `gws: command not found` | Install the `gws` CLI and add it to your PATH. See [gws CLI repo](https://github.com/googleworkspace/cli) |
| `.env` not found | Copy `.env.example` to `.env` and set your `GOOGLE_API_KEY` (see Step 3) |
