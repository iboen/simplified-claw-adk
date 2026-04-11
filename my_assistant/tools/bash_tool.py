import subprocess
import platform
import shutil


def bash(command: str) -> str:
    """Executes a shell command and returns the standard output and error.

    On macOS/Linux, commands run via the default system shell (/bin/sh).
    On Windows, the function attempts to use Git Bash if available,
    falling back to cmd.exe otherwise.

    Args:
        command: The shell command to execute.
    """
    system = platform.system()

    try:
        if system == "Windows":
            bash_path = shutil.which("bash")
            if bash_path:
                # Use Git Bash (or WSL bash) so Unix commands work on Windows
                result = subprocess.run(
                    [bash_path, "-c", command],
                    capture_output=True,
                    text=True,
                    check=True,
                )
            else:
                # Fallback to cmd.exe
                result = subprocess.run(
                    command,
                    shell=True,
                    capture_output=True,
                    text=True,
                    check=True,
                )
        else:
            # macOS / Linux — use the default system shell
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                check=True,
            )
        return f"Output:\n{result.stdout}\nErrors:\n{result.stderr}"
    except subprocess.CalledProcessError as e:
        return (
            f"Execution failed with exit code {e.returncode}.\n"
            f"Output:\n{e.stdout}\n"
            f"Errors:\n{e.stderr}"
        )
    except FileNotFoundError:
        return (
            "Error: Could not find a suitable shell to execute the command. "
            "On Windows, please install Git for Windows "
            "(https://gitforwindows.org/) to get a compatible bash shell."
        )
    except Exception as e:
        return f"An error occurred: {str(e)}"
