from bui import components
import showinfm

from ohmygit_sidecar import levels

class LevelUI:
    def __init__(self):
        self.title = components.Label("title")
        self.open_folder = components.Button("Open folder", on_click=self._open_folder, enabled=False)
        self.level = None
    
    def ui(self) -> components.Column:
        return components.Column(
            self.title,
            self.open_folder
        )

    def load(self, level: levels.Level):
        self.title.text = level.title
        self.level = level
        self.open_folder.enabled = True

    def _open_folder(self):
        showinfm.show_in_file_manager(str(self.level.saves))
