import textwrap
from collections.abc import Callable

import showinfm
from bui import components

from ohmygit_sidecar import levels, stats


def _wrap(text: str) -> str:
    return "\n".join(textwrap.wrap(text, width=100, drop_whitespace=False, replace_whitespace=False))


class LevelUI:
    def __init__(self, tools: components.Component, on_close: Callable[[levels.Level], None]):
        self._on_close = on_close
        self._level: levels.Level | None = None
        self.ui = components.Column(visible=False)
        self._title = components.Label("title", bold=True, weight=3)
        self._description = components.Label("description")
        self._cli_hints = components.Label("")
        self._cli_suggestions = components.Label("")
        self._cli_hints_panel = components.Panel("Terminal hints", self._cli_hints, self._cli_suggestions, collapsed=True)
        self._winning_conditions_parent = components.Column()
        self._winning_conditions: list[components.Label] = []
        self._congrats = components.Label("congrats")
        self._git_init_button = components.Button("Run: git init", on_click=self._git_init)
        self._congrats_parent = components.Box(
            components.Label("Congratulations!"),
            self._congrats,
            components.Button("Continue", on_click=self._close),
        )
        self._check_button = components.Button("Check", on_click=self._refresh, weight=0.25)
        self._level_id = components.Label("", enabled=False, align="right")
        self.ui.add(
            components.Row(
                self._title,
                components.Button("Open folder", on_click=self._open_folder),
                components.Button("Menu", on_click=self._close),
            ),
            components.Box(self._description),
            self._cli_hints_panel,
            components.Row(
                self._winning_conditions_parent,
                self._check_button,
            ),
            tools,
            self._git_init_button,
            self._congrats_parent,
            self._level_id
        )

    def load(self, level: levels.Level):
        self._title.text = level.title
        self._description.text = _wrap(level.description)
        self._congrats.text = _wrap(level.congrats)

        cli_hints_available = len(level.cli) > 0
        self._cli_hints.visible = cli_hints_available
        self._cli_hints.text = _wrap(level.cli)
        cli_suggestions_available = len(level.cards) > 0
        self._cli_suggestions.visible = cli_suggestions_available
        self._cli_suggestions.text = f"Suggestions: {level.cards}"
        self._cli_hints_panel.visible = cli_hints_available or cli_suggestions_available
        self._cli_hints_panel.collapsed = True
        self._level_id.text = f"ID: {level.name}"

        self._level = level
        self._refresh()
        self.ui.visible = True

    def _open_folder(self):
        showinfm.show_in_file_manager(str(self._level.main_repo.path))

    def _close(self):
        self.ui.visible = False
        self._on_close(self._level)

    def _git_init(self):
        self._level.run_git_init()
        self._refresh()

    def _refresh(self):
        success = True
        index = 0

        while index < len(self._level.winning_conditions):
            label = self._get_or_create_winning_condition(index)
            condition = self._level.winning_conditions[index]
            label.text = _wrap(condition.title)
            result = condition.evaluate()
            label.set("icon", "CHECKMARK" if result else 'X')
            if not result:
                success = False
            label.visible = True
            index += 1
        while index < len(self._winning_conditions):
            self._winning_conditions[index].visible = False
            index += 1

        self._check_button.enabled = not success
        self._congrats_parent.visible = success
        if success:
            stats.level_completed(self._level.name)
            self._level.perform_actions()

        repo_exists = self._level.main_repo.exists()
        self._git_init_button.visible = "init" in self._level.cards and not repo_exists

    def _get_or_create_winning_condition(self, index: int) -> components.Label:
        if index < len(self._winning_conditions):
            return self._winning_conditions[index]
        else:
            label = components.Label("")
            self._winning_conditions.append(label)
            self._winning_conditions_parent.add(label)
            return label
