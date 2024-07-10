from src.codegen_helper.conditions.traverse_condition import *

def process_values(self, expression: Value, indent: str, register: str) -> str:
    assembly_code = ""
    print(expression)
    if expression.variable is not None:
        assembly_code += f"{indent} mov {register}, [{expression.variable}]"
    elif expression.int_value is not None:
        assembly_code += f"{indent} mov {register}, {expression.int_value}"
    elif expression.char_value is not None:
        assembly_code += f"{indent} mov {register}, {expression.char_value}"
    elif expression.str_value is not None:
        assembly_code += f"{indent} mov {register}, {expression.str_value}"
    elif expression.boolean_value is not None:
        assembly_code += f"{indent} mov {register}, {boolean_value[expression.boolean_value]}"

    elif expression.array_index is not None and expression.array_name is not None:
        array_type = self.get_array_type(expression.array_name)
        print(array_type)
        if array_type == '.string_array':
            assembly_code += f'{indent} mov {register}, [{expression.array_name} + {expression.array_index} * 8]'

        elif array_type == '.integer_array':
            print(expression.array_index)

            if expression.array_index.isdigit():
                assembly_code += f'{indent} mov rcx, [{expression.array_name} + {expression.array_index} * 8]\n\t'
                assembly_code += f'{indent} mov {register}, [rcx]\n\t'
            else:
                assembly_code += f'{indent} mov rdx, [{expression.array_index}]\n\t'
                assembly_code += f'{indent} mov rcx, [{expression.array_name} + rdx * 8]\n\t'
                assembly_code += f'{indent} mov {register}, [rcx]\n'

        elif array_type == '.boolean_array':
            if expression.array_index.isdigit():
                assembly_code += f'{indent}movzx rax, byte ptr [{expression.array_name} + {expression.array_index}]\n\t'
            else:
                # f'{indent} movzx rsi, byte ptr [{expression.array_name} + {expression.array_index}]'
                assembly_code += f'{indent}mov rdx, [{expression.array_index}]\n\t'
                assembly_code += f'{indent} movzx rax, byte ptr [{expression.array_name} + rdx]\n\t'
                #assembly_code += f'{indent}mov rdx, [{expression.array_index}]\n\t'
                #assembly_code += f'{indent} movzx rcx, byte ptr [{expression.array_name} + rdx]\t# Laden des Bytes mit Zero-Extension\n\t'
                #assembly_code += f'{indent}mov {register}, [rcx]\n'
        elif array_type == '.integer_space_array':
            if expression.array_index.isdigit():
                self.assembly_code.append(f'    lea {register}, [{expression.array_name} + {expression.array_index} * 8]\n')
            else:
                self.assembly_code.append(f'    mov rdx, [{expression.array_index}]\n')
                self.assembly_code.append(f'    lea rcx, [{expression.array_name} + rdx * 8]\t # ; Lade die Adresse des Index-Elements in rcx\n')
                self.assembly_code.append(f'    mov {register}, [rcx]\n')


        else:
            assembly_code += f'{indent} mov {register}, [{expression.array_name} + {expression.array_index} * 8]'

    return assembly_code



boolean_value = {
    'true': '1',
    'false': '0'
}
