
def process_print_statement(self, values):
    self.print_function_counter += 1
    for index, value in enumerate(values):
        if 'str_value' in value:
            self.assembly_code.append(f'    # Print str_value: {value["str_value"]}\n')
            label_name = f'str_{self.print_function_counter}_{index}'
            self.asciz_variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
            self.assembly_code.append(f'    lea rsi, [{label_name}]\n')
            self.assembly_code.append('    call print_string\n\n')
        elif 'variable' in value:
            var_type = self.get_variable_type(value["variable"])
            if var_type == '.asciz':
                self.assembly_code.append(f'    # Print variable: {value["variable"]}\n')
                self.assembly_code.append(
                    f'    lea rsi, [{value["variable"]}]\t\t# Lade die Adresse des Strings in RSI\n')
                self.assembly_code.append('    call print_string\n\n')
            elif var_type == '.byte':
                self.assembly_code.append(f'    # Print variable: {value["variable"]}\n')
                self.assembly_code.append(
                    f'    movzx rsi, byte ptr [{value["variable"]}]\t\t'
                    f'# Lade die Adresse des Strings in RSI\n')
                self.assembly_code.append('    call print_boolean\n\n')
            else:
                self.assembly_code.append(f'    # Print variable_value: {value["variable"]}\n')
                self.assembly_code.append(f'    mov rsi, [{value["variable"]}]\n')
                self.assembly_code.append('    call print_integer\n\n')
        elif 'array' in value:
            # print(value)
            array_type = self.get_array_type(value.get('array'))
            if array_type == '.string_array':
                self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["integer_index"]} * 8]\n')
                self.assembly_code.append('    call print_string\n\n')
            elif array_type == '.integer_array':
                if "integer_index" in value:
                    self.assembly_code.append(f'    mov rax, [{value["array"]} + {value["integer_index"]} * 8]\n')
                    self.assembly_code.append(f'    mov rsi, [rax]\n')
                else:
                    self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                    self.assembly_code.append(f'    mov rcx, [{value["array"]} + rdx * 8]\n')
                    self.assembly_code.append(f'    mov rsi, [rcx]\n')
                self.assembly_code.append('    call print_integer\n\n')
            elif array_type == '.boolean_array':
                if "integer_index" in value:
                    self.assembly_code.append(
                        f'    movzx rsi, byte ptr [{value["array"]} + {value["integer_index"]}]'
                        f'\t\t# Laden des Bytes mit Zero-Extension\n')
                else:
                    print(f"\n\n\n{value}\n\n\n\n")
                    self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n\t')
                    self.assembly_code.append(f'    movzx rsi, byte ptr [{value["array"]} + rdx]\n\t')
                self.assembly_code.append('    call print_boolean\n\n')

            elif array_type == '.integer_space_array':

                if "integer_index" in value:
                    self.assembly_code.append(f'    mov rax, [{value["array"]} + {value["integer_index"]} * 8]\n')
                    self.assembly_code.append(f'    lea rsi, [rax]\n')
                else:
                    self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                    self.assembly_code.append(f'    mov rcx, [{value["array"]} + rdx * 8]\n')
                    self.assembly_code.append(f'    lea rsi, [rcx]\n')
                self.assembly_code.append('    call print_integer\n\n')
            else:
                self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["index"]} * 8]\n')
                self.assembly_code.append('    call print_string\n\n')

