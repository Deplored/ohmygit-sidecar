import logging
from pathlib import Path

from ohmygit_sidecar import consts, saves
from ohmygit_sidecar.bash import Bash
from ohmygit_sidecar.parsing import Parser

LEVELS = Path('levels')

logger = logging.getLogger(__name__)

class Level:
    def __init__(self, path: Path):
        self.path = path
        self.saves = saves.savepath(path)
        self._bash = Bash(self.saves)

        parser = Parser()
        parser.parse(self.path)
        try:
            self.title = parser.params['title']
            self.description = '\n'.join(parser.sections['description'])
            self.congrats = '\n'.join(parser.sections.get('congrats', []))
            self.actions = "\n".join(parser.sections.get("actions", []))
            self.setup = parser.sections.get('setup', [])
            self.win = parser.sections.get('win', [])
        except KeyError:
            logger.error('Failed to parse %s', self.path)
            raise

    def load(self):
        self.saves.mkdir(parents=True, exist_ok=True)
        if not self._bash.repo_exists():
            self._init()

    def _init(self):
        self._bash.init(self.setup)


class Chapter:
    def __init__(self, name: str):
        self.name= name
        self.path = LEVELS.joinpath(name)
        self.levels = [Level(self.path.joinpath(name)) for name in self.path.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(name) > 0]


chapters = [Chapter(line) for line in LEVELS.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(line) > 0]
