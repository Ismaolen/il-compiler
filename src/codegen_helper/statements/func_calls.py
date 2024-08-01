
def process_function_calls(self, function_ast):
    function_name = function_ast['function_name']
    self.assembly_code.append(f'    call {function_name}\n')
    return
    value = function_ast['value']
    if function_name == 'putchar' and 'char_value' in value:

        self.assembly_code.append(f'    mov rdi, {value["char_value"]}\n')
        self.assembly_code.append(f'    call {function_name}\n')


    elif function_name == 'puts' and 'str_value' in value:
        self.print_function_counter += 1
        self.assembly_code.append(f'    # Print str_value: {value["str_value"]}\n')
        label_name = f'str_{self.print_function_counter}_{function_name}'
        self.asciz_variables.append(f'{label_name}: .asciz "{value["str_value"]}"')

        self.assembly_code.append(f'    lea rdi, [{label_name}]\n')
        self.assembly_code.append(f'    call {function_name}\n')
        print()
