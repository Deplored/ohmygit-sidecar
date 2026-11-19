import logging
from pathlib import Path

from ohmygit_sidecar import consts, saves
from ohmygit_sidecar.parsing import Parser

LEVELS = Path('levels')

logger = logging.getLogger(__name__)

class Level:
    def __init__(self, path: Path):
        self.path = path
        self.saves = saves.savepath(path)

        parser = Parser()
        parser.parse(self.path)
        try:
            self.title = parser.params['title']
            self.description = '\n'.join(parser.sections['description'])
            self.congrats = '\n'.join(parser.sections.get('congrats', []))
            self.setup = parser.sections.get('setup', [])
            self.win = parser.sections.get('win', [])
        except KeyError:
            logger.error('Failed to parse %s', self.path)
            raise

class Chapter:
    def __init__(self, name: str):
        self.name= name
        self.path = LEVELS.joinpath(name)
        self.levels = [Level(self.path.joinpath(name)) for name in self.path.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(name) > 0]


chapters = [Chapter(line) for line in LEVELS.joinpath('sequence').read_text(encoding=consts.ENCODING).splitlines() if len(line) > 0]
