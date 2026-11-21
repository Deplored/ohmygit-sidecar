import json

from ohmygit_sidecar import consts, saves, tools_predefined


class Tool:
    def __init__(self, name: str = "", path: str = "", argument: str = ""):
        self.name = name
        self.path = path
        self.argument = argument

    @classmethod
    def from_entry(cls, entry):
        tool = Tool()
        tool.__dict__.update(entry)
        return tool

def _load_data() -> list[Tool]:
    output = []
    if saves.tools.exists():
        for entry in json.loads(saves.tools.read_text(encoding=consts.ENCODING)):
            output.append(Tool.from_entry(entry))
    else:
        output.extend([Tool(p.name, p.path, p.arguments) for p in tools_predefined.all if p.discover()])
    return output

data = _load_data()

def save():
    saves.tools.parent.mkdir(parents=True, exist_ok=True)
    saves.tools.write_text(json.dumps([vars(tool) for tool in data]), encoding=consts.ENCODING)

save()
