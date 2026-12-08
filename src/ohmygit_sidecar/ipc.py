import logging
import platform
import subprocess

logger = logging.getLogger(__name__)

launch_via_shell = platform.system() == "Windows"

def available(executable: str):
    try:
        return evaluate(["where", executable])
    except FileNotFoundError:
        return evaluate(["which", executable])

def evaluate(command: list[str], cwd: str = ".", env: dict[str,str]|None = None) -> bool:
    try:
        run(command, cwd, env)
        return True
    except subprocess.CalledProcessError:
        return False

def launch(command: list[str], cwd: str = ".", env: dict[str,str]|None = None):
    logger.info("Launching at %s: %s", cwd, command)
    subprocess.Popen(command, cwd=cwd, shell=launch_via_shell, env=env)

def run(command: list[str], cwd: str = ".", env: dict[str,str]|None = None):
    logger.info("Running at %s: %s", cwd, command)
    subprocess.run(command, cwd=cwd, check=True, env=env)
