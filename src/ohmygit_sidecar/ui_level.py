from collections.abc import Callable

import showinfm
from bui import components

from ohmygit_sidecar import levels


class LevelUI:
    def __init__(self, on_close: Callable[[levels.Level], None]):
        self._on_close = on_close
        self._level: levels.Level | None = None
        self.ui = components.Column(visible=False)
        self._title = components.Label("title", weight=3)
        self.ui.add(
            components.Row(
                self._title,
                components.Button("Open folder", on_click=self._open_folder),
                components.Button("Menu", on_click=self._close),
            )
        )

    def load(self, level: levels.Level):
        self._title.text = level.title
        self._level = level
        self.ui.visible = True

    def _open_folder(self):
        showinfm.show_in_file_manager(str(self._level.saves))

    def _close(self):
        self.ui.visible = False
        self._on_close(self._level)
