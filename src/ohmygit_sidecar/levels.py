import logging
from pathlib import Path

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
            if len(line) == 0:
                self._apply(bash)
            elif line.startswith("#"):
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


class Level:
    def __init__(self, path: Path):
        self.path = path
        self.saves = saves.savepath(path)
        self._bash = Bash(self.saves)

        parser = Parser()
        parser.parse(self.path)
        try:
            self.title = parser.params['title']
            self.cards = parser.params.get('cards', "")
            self.description = '\n'.join(parser.sections['description'])
            self.cli: str = "\n".join(parser.sections.get("cli", []))
            self.congrats = '\n'.join(parser.sections.get('congrats', []))
            self.actions = "\n".join(parser.sections.get("actions", []))
            self.setup = parser.sections.get('setup', [])
            self.winning_conditions: list[WinningCondition] = (
                WinningConditionsParser().parse(
                    parser.sections.get("win", []), self._bash
                )
            )
        except KeyError:
            logger.error("Failed to parse %s", self.path)
            raise

    def load(self):
        self.saves.mkdir(parents=True, exist_ok=True)
        if not self._bash.repo_exists():
            self._bash.init(self.setup)

    def run_git_init(self):
        self._bash.init([])

    def perform_actions(self):
        self._bash.run(self.actions)


class Chapter:
    def __init__(self, name: str):
        self.name= name
        self.path = LEVELS.joinpath(name)
        self.levels = [Level(self.path.joinpath(name)) for name in self.path.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(name) > 0]


chapters = [Chapter(line) for line in LEVELS.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(line) > 0]
