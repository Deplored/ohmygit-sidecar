import logging
from pathlib import Path

from ohmygit_sidecar import consts

logger = logging.getLogger(__name__)



class Parser:
    def __init__(self):
        self.params: dict[str, str] = {}
        self.sections: dict[str, list[str]] = {}
        self._section_name: str|None = None
        self._section_content: list[str] = []

    def parse(self, path: Path):
        data = path.read_text(encoding=consts.ENCODING)
        for line in data.splitlines():
            if line.startswith('['):
                self._add_section()
                self._section_name = line.strip('[]')
                continue
            if self._section_name is None:
                if len(line) == 0:
                    continue
                try:
                    parts = line.split('=')
                    self.params[parts[0].strip()] = parts[1].strip()
                except IndexError:
                    logger.error('Failed to parse param from %s: "%s"', path, line)
                    raise
            else:
                self._section_content.append(line)
        self._add_section()

    def _add_section(self):
        if self._section_name is not None:
            self.sections[self._section_name] = self._section_content
        self._section_name = None
        self._section_content = []
