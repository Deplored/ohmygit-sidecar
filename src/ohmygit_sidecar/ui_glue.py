from bui import components

from ohmygit_sidecar.levels import Level
from ohmygit_sidecar.ui_level import LevelUI

class Glue:
    def __init__(self):
        self.tabs: components.Tabs | None = None
        self.level = LevelUI()

    def open(self, level: Level):
        self.level.load(level)
        self.tabs.select(1)
        self.tabs.enabled = True
