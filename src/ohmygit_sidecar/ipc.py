import logging
import subprocess

logger = logging.getLogger(__name__)

def evaluate(command: list[str], cwd: str = ".") -> bool:
    try:
        run(command, cwd)
        return True
    except subprocess.CalledProcessError:
        return False

def launch(command: list[str], cwd: str = "."):
    logger.info("Launching at %s: %s", cwd, command)
    subprocess.Popen(command, cwd=cwd, shell=True)

def run(command: list[str], cwd: str = "."):
    logger.info("Running at %s: %s", cwd, command)
    subprocess.run(command, cwd=cwd, check=True)
