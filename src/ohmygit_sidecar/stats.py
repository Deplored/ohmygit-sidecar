import json

from ohmygit_sidecar import consts, saves

completed_levels: list[str] = []

_COMPLETED_LEVELS = "completed_levels"


if saves.stats.exists():
    data = json.loads(saves.stats.read_text(encoding=consts.ENCODING))
    completed_levels = data['completed_levels']

def save():
    saves.stats.write_text(json.dumps({_COMPLETED_LEVELS: completed_levels}), encoding=consts.ENCODING)

def level_completed(name: str):
    if name not in completed_levels:
        completed_levels.append(name)
        save()
