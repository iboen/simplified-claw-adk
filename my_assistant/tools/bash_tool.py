import subprocess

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
