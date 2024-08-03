
from dataclasses import dataclass

from logger.logger import print_status


class Offset:
    def __init__(self, initial_value=0):
        self.value: int = initial_value

    def increase(self, size: int):
        self.value += size

    def current(self):
        return self.value

@dataclass
class VariableInfo:
    offset: int
    type: str




def calc_var_offsets(type: str, var_name: str, current_offset: Offset, variable_offsets: dict):
    size = {'integer': 8, 'boolean': 1, 'char': 1, 'string': 8, 'array': 8, 'void': 0}.get(type, 8)
    current_offset.increase(size)
    variable_offsets[var_name] = VariableInfo(offset=current_offset.current(), type=type)

    print(f"\nIch bin hier calc_var_offsets: "
          f"variable_offsets: {variable_offsets}\n"
          f"type: {type}\n"
          f"var_name: {var_name}\n"
          f"current_offset: {current_offset}\n")

# Funktion, die den Offset des zuletzt hinzugefügten Elements im Wörterbuch zurückgibt
def get_last_offset(variable_offsets):
    print(f"get_last_offset:\t{variable_offsets}\n")
    last_key = next(reversed(variable_offsets.keys()))

    return variable_offsets[last_key]['offset']

def get_var_offset(variable_offsets: dict, var_name: str):
    print("get_var_offset:\t", variable_offsets, "\n")
    if var_name in variable_offsets:

        try:
            if isinstance(variable_offsets[var_name], VariableInfo):
                print("get_var_offset:\t", variable_offsets, "\n")
                return variable_offsets[var_name].offset
        # Prüfen, ob der Eintrag ein Offset-Objekt ist
        except:
            print_status("Get offset", TypeError(f"Unsupported type for offset entry: {type(variable_offsets[var_name])}"))
    else:
        print_status("Get offset", Exception(f"Variable {var_name} does not exist"))

def get_var_type(variable_offsets: dict, var_name: str):
    if var_name in variable_offsets:
        return variable_offsets[var_name].type
    else:
        print_status("Get offset", Exception(f"Variable {var_name} not exist"))