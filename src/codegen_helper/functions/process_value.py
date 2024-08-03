from src.codegen_helper.conditions.traverse_condition import Value
from src.codegen_helper.functions.offset import get_var_offset
from src.codegen_helper.functions.registers import memory_to_register


def process_values_f(self, expression: Value, indent: str, register: str, variable_offsets: dict) -> str:
    assembly_code = ""
    if expression.variable is not None:
        offset = get_var_offset(variable_offsets, expression.variable)
        assembly_code += f"{indent}mov {register}, QWORD PTR [rbp-{offset}]  # Load local variable\n"
    elif expression.int_value is not None:
        assembly_code += f"{indent}mov {register}, {expression.int_value}  # Load integer literal\n"
    elif expression.char_value is not None:
        char_val = ord(expression.char_value.strip("'"))  # Assuming char_value is surrounded by quotes
        assembly_code += f"{indent}mov {register}, {char_val}  # Load char literal\n"
    elif expression.str_value is not None:
        # Assuming str_value is a label to a string literal
        assembly_code += f"{indent}lea {register}, [{expression.str_value}]  # Load address of string\n"
    elif expression.boolean_value is not None:
        bool_val = boolean_value[expression.boolean_value]  # Use dictionary to convert boolean to 0 or 1
        assembly_code += f"{indent}mov {register}, {bool_val}  # Load boolean value\n"

    return assembly_code

boolean_value = {
    'true': '1',
    'false': '0'
}

