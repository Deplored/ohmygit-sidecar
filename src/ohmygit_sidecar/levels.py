import logging
from pathlib import Path
from subprocess import CalledProcessError

from ohmygit_sidecar import consts, saves
from ohmygit_sidecar.bash import Bash
from ohmygit_sidecar.parsing import Parser

LEVELS = Path('levels')

logger = logging.getLogger(__name__)

class WinningCondition:
    def __init__(self, title: str, command: str, bash: Bash):
        self.title = title
        self.command = command
        self._bash = bash

    def evaluate(self) -> bool:
        return self._bash.evaluate(self.command)


class WinningConditionsParser:
    def __init__(self):
        self.output: list[WinningCondition] = []
        self.title: str | None = None
        self.command: list[str] = []

    def parse(self, data: list[str], bash: Bash) -> list[WinningCondition]:
        for line in data:
            if line.startswith("#"):
                self._apply(bash)
                self.title = line[1:]
            else:
                self.command.append(line)

        self._apply(bash)
        return self.output

    def _apply(self, bash: Bash):
        if self.title is not None:
            self.output.append(
                WinningCondition(self.title, "\n".join(self.command), bash)
            )
            self.title = None
            self.command.clear()

YOURS = "yours"

class LevelRepo:
    def __init__(self, name: str, path: Path, setup: str, winning_conditions: list[str], actions: str, gitconfig: Path):
        self.name = name
        self.path = path
        self.setup = setup
        self.actions = actions

        self._bash = Bash(path, gitconfig)
        self.winning_conditions = WinningConditionsParser().parse(winning_conditions, self._bash)

    def preload(self):
        self.path.mkdir(parents=True, exist_ok=True)
        if not self._bash.repo_exists():
            self.run_git_init()
            self._bash.run(consts.GIT_CONFIG_COMMANDS)

    def load(self):
        if self.setup:
            self._bash.run(self.setup)

    def perform_actions(self):
        try:
            self._bash.run(self.actions)
        except CalledProcessError:
            pass

    def run_git_init(self):
        self._bash.run("git init\ngit symbolic-ref HEAD refs/heads/main")

    def exists(self):
        return self.path.joinpath(".git").exists()

    def add_remote(self, name: str):
        self._bash.run(f"git remote add {name} ../{name}")

class Level:
    def __init__(self, name: str, path: Path, chapter_name: str):
        self.name = name
        self.path = path
        self.chapter_name = chapter_name
        self.saves = saves.savepath(path)
        self.gitconfig = self.saves.joinpath("gitconfig")
        self._bash = Bash(self.saves, self.gitconfig)

        parser = Parser()
        parser.parse(self.path)
        try:
            self.title = parser.params['title']
            self.cards = parser.params.get('cards', "")
            self.description = '\n'.join(parser.sections['description'])
            self.cli: str = "\n".join(parser.sections.get("cli", []))
            self.congrats = '\n'.join(parser.sections.get('congrats', []))
            self.winning_conditions = []

            self.repos = []
            raw_repo_names = [section_name.replace("setup", "") for section_name in parser.sections if section_name.startswith("setup")]
            for raw_repo_name in raw_repo_names:
                repo_name = raw_repo_name.strip() or YOURS
                repo = LevelRepo(
                    repo_name,
                    self.saves.joinpath(repo_name),
                    "\n".join(parser.sections.get(f"setup{raw_repo_name}", [])),
                    parser.sections.get(f"win{raw_repo_name}", parser.sections.get("win", []) if repo_name == YOURS else []),
                    "\n".join(parser.sections.get(f"actions{raw_repo_name}", [])),
                    self.gitconfig
                )
                self.winning_conditions.extend(repo.winning_conditions)
                if repo_name == YOURS:
                    self.main_repo = repo
                self.repos.append(repo)
        except KeyError:
            logger.error("Failed to parse %s", self.path)
            raise

    def load(self):
        self.saves.mkdir(parents=True, exist_ok=True)
        if self.gitconfig.exists():
            return
        self.gitconfig.write_text(consts.GIT_CONFIG)
        for repo in self.repos:
            repo.preload()
        for repo in self.repos:
            for other_repo in self.repos:
                if repo != other_repo:
                    repo.add_remote(other_repo.name)
        for repo in self.repos:
            repo.load()

    def run_git_init(self):
        self.main_repo.run_git_init()

    def perform_actions(self):
        for repo in self.repos:
            repo.perform_actions()


class Chapter:
    def __init__(self, name: str):
        self.name= name
        self.path = LEVELS.joinpath(name)
        self.levels = [Level(f"{name}/{level_name}", self.path.joinpath(level_name), name) for level_name in self.path.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(level_name) > 0]


chapters = [Chapter(line) for line in LEVELS.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(line) > 0]
