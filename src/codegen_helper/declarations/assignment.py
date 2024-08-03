
def process_arithmetic_assignment(self, assignment):
    variable = assignment['variable']
    expression = assignment['expression']
    self.evaluate_expression(expression)
    self.assembly_code.append(f'    mov [{variable}], rax\n')

def process_single_value_assignment(self, assignment):
    variable = assignment['variable']
    value = assignment['value']
    self.single_value_assignment(value, variable)

def process_array_assignment_with_arithmetic_operations(self, assignment):
    self.assembly_code.append(f'    # Process array assignment with arithmetic operations \n')
    expression = assignment['expression']
    self.evaluate_expression(expression)

    if "integer_index" in assignment:
        self.assembly_code.append(f'    # assignment\n')
        self.assembly_code.append(f'    mov r11, [{assignment["array"]} + {assignment["integer_index"]} * 8]\n')
        self.assembly_code.append(f'    mov [r11], rax\n')
    else:
        self.assembly_code.append(f'    # assignment\n')
        self.assembly_code.append(f'    mov rdx, [{assignment["variable_index"]}]\n')
        self.assembly_code.append(f'    mov r11, [{assignment["array"]} + rdx * 8]\n')
        self.assembly_code.append(f'    mov [r11], rax\n')

    """
    # Stelle sicher, dass der Index (hier x8) innerhalb der Array-Grenzen liegt
    mov rdx, [x8]      # Angenommen x8 hält den Index

    # Berechne die Adresse für den Array-Zugriff
    mov rsi, [a_1_to_8 + rdx * 8]  # Multipliziere den Index mit 8 und addiere zur Basisadresse des Arrays

    # Führe die Zuweisung durch
    mov [rsi], rax     # Speichere den Wert von rax an der berechneten Adresse
    """



def array_single_value_assignment(self, assignment):
    print(assignment)
    array_name = assignment['array']
    array_type = self.get_array_type(array_name)
    value = assignment['value']

    self.assembly_code.append(f'    # Array_Single_Value_Assignment\n')
    self.assembly_code.append(f'    # Array_name= {assignment["array"]}, Array_type={array_type}, ')


    if array_type == '.integer_space_array':
        if "integer_index" in assignment:
            self.assembly_code.append(f'\t# Index= {assignment["integer_index"]}, Value= {assignment["value"]}\n')
            self.assembly_code.append(f'    lea r11, [{assignment["array"]} + {assignment["integer_index"]} * 8]\n')
        else:
            self.assembly_code.append(f'\t# Variable_index= {assignment["variable_index"]}, Value= {assignment["value"]}\n')
            self.assembly_code.append(f'    mov rdx, [{assignment["variable_index"]}]\n')
            self.assembly_code.append(f'    lea r11, [{assignment["array"]} + rdx * 8]\n')
            # self.assembly_code.append(f'    lea r11, [rcx]\n')

    else:
        if "integer_index" in assignment:
            self.assembly_code.append(f'\t# Index= {assignment["integer_index"]}, Value= {assignment["value"]}\n')
            self.assembly_code.append(f'    mov r11, [{array_name} + {assignment["integer_index"]} * 8]\n')
            # self.assembly_code.append(f'    mov [r11], rax\n')
        else:
            self.assembly_code.append(f'\t# Variable_index= {assignment["variable_index"]}, Value= {assignment["value"]}\n')
            self.assembly_code.append(f'    mov rdx, [{assignment["variable_index"]}]\n')
            self.assembly_code.append(f'    mov r11, [{array_name} + rdx * 8]\n')
            # self.assembly_code.append(f'    mov [r11], rax\n')



    if 'int_value' in value:
        self.assembly_code.append(f'    mov rax, {value["int_value"]}\n')
        self.assembly_code.append(f'    mov [r11], rax\n\n')
    elif 'str_value' in value:
        label_name = f'str_assign_{self.print_function_counter}'
        self.asciz_variables.append(f'{label_name}: .asciz "{value["str_value"]}"\n')
        self.assembly_code.append(f'    lea rsi, [{label_name}]\n')
        self.assembly_code.append(f'    lea rdi, [r11]\n')
        self.assembly_code.append(f'    call strcpy\n\n')
    elif 'char_value' in value:
        self.assembly_code.append(f'    mov rax, {value["char_value"]}\n')
        self.assembly_code.append(f'    mov [r11], rax\n\n')
    elif 'boolean_value' in value:
        self.assembly_code.append(f'    mov rax, {1 if value["boolean_value"] == "true" else 0}\n')
        self.assembly_code.append(f'    mov [r11], rax\n\n')
    if 'variable' in value:
        print(value)
        self.assembly_code.append(f'    mov rax, [{value["variable"]}]\n')
        self.assembly_code.append(f'    mov [r11], rax\n\n')



def single_value_assignment(self, value, variable):
    if 'int_value' in value:
        self.assembly_code.append(f'    mov rax, {value["int_value"]}\n')
        self.assembly_code.append(f'    mov [{variable}], rax\n')
    elif 'str_value' in value:
        label_name = f'str_assign_{self.print_function_counter}'
        self.asciz_variables.append(f'{label_name}: .asciz "{value["str_value"]}"\n')
        self.assembly_code.append(f'    lea rsi, [{label_name}]\n')
        self.assembly_code.append(f'    lea rdi, [{variable}]\n')
        self.assembly_code.append(f'    call strcpy')
    elif 'char_value' in value:
        self.assembly_code.append(f'    mov rax, {value["char_value"]}\n')
        self.assembly_code.append(f'    mov [{variable}], rax\n')
    elif 'boolean_value' in value:
        self.assembly_code.append(f'    mov rax, {1 if value["boolean_value"] == "true" else 0}\n')
        self.assembly_code.append(f'    mov [{variable}], rax\n')
    if 'variable' in value:
        self.assembly_code.append(f'    mov rax, [{value["variable"]}]\n')
        self.assembly_code.append(f'    mov [{variable}], rax\n')

