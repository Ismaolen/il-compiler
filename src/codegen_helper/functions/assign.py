from src.codegen_helper.functions.expr import evaluate_expression_f
from src.codegen_helper.functions.offset import get_var_offset, get_var_type


def assign_value_to_func_params(assembly_code: list, assign_parameters: dict, variable_offsets: dict):
    assembly_code.append(f"    # Assign values to function parameters:\n")
    registers = ["rdi", "rsi", "rdx", "rcx", "r8", "r9"]  # Die üblichen Parameterregister
    register_index = 0

    for param in assign_parameters:
        param = param["variable"]

        # Zuordnen der Parameter zu den Registern oder zum Stack
        if register_index < len(registers):
            # Parameter in Register speichern
            reg = registers[register_index]
            offset = get_var_offset(variable_offsets, param)
            assembly_code.append(f"    # Assign function parameter: {register_index} [rbp-{offset}] to {reg}\n")
            assembly_code.append(f'    mov {reg}, [rbp-{offset}]\n')
            register_index += 1

# Bestimmung des Werttyps und6 Generierung des entsprechenden Codes
#if reg is not None:
#    assembly_code.append(f"    # Assign register: {reg} to {var_name}: [rbp-{offset}]\n")
#    assembly_code.append(f"    mov [rbp-{offset}], {reg}\n\n")


def process_single_value_assignment_f(self, assignment, assembly_code, current_offset, variable_offsets):
    # Extrahiere Variablenname und Wert aus der Zuweisung
    variable_name = assignment['variable']
    value = assignment['value']


    # Hole den Offset der Zielvariablen aus dem Offset-Wörterbuch
    var_offset = get_var_offset(variable_offsets, variable_name)

    var_type = get_var_offset(variable_offsets, variable_name)

    # Generiere Assembly-Code basierend auf dem Typ des Wertes
    if 'int_value' in value:
        # Ganzzahlige Zuweisung
        assembly_code.append(f"    mov QWORD PTR [rbp-{var_offset}], {value['int_value']}  # Assign integer to {variable_name}\n")
    elif 'boolean_value' in value:
        # Boolesche Zuweisung
        bool_value = 1 if value['boolean_value'] == 'true' else 0
        assembly_code.append(f"    mov QWORD PTR [rbp-{var_offset}], {bool_value}  # Assign boolean to {variable_name}\n")
    elif 'char_value' in value:
        # Charakter Zuweisung
        char_value = ord(value['char_value'])  # Konvertiere char in ASCII-Wert
        assembly_code.append(f"    mov BYTE PTR [rbp-{var_offset}], {char_value}  # Assign char to {variable_name}\n")
    elif 'variable' in value:
        # Hole den Offset der Zielvariablen aus dem Offset-Wörterbuch
        src_var_offset = get_var_offset(variable_offsets, value['variable'])




        if var_type == 'integer' or var_type == 'boolean':
            assembly_code.append(f"    mov rax, QWORD PTR [rbp-{src_var_offset}]\n")
            assembly_code.append(f"    mov QWORD PTR [rbp-{var_offset}], rax  # Copy {value['variable']} to {variable_name}\n")
        elif var_type == 'char':
            assembly_code.append(f"    mov al, BYTE PTR [rbp-{src_var_offset}]\n")
            assembly_code.append(f"    mov BYTE PTR [rbp-{var_offset}], al  # Copy {value['variable']} to {variable_name}\n")
    elif 'str_value' in value:
        # Zuweisung von einem String-Literal (hier behandelt als Pointer zu einem String)
        assembly_code.append(f"    lea rax, [{value['str_value']}]\n")
        assembly_code.append(f"    mov QWORD PTR [rbp-{var_offset}], rax  # Initialize {variable_name} with address of string\n")



def process_arithmetic_assignment_f(self, assignment, assembly_code, current_offset, variable_offsets):
    # Extrahiere den Variablennamen, an den das Ergebnis zugewiesen werden soll
    variable_name = assignment["variable"]

    var_offset = get_var_offset(variable_offsets, variable_name)
    var_type = get_var_type(variable_offsets, variable_name)




    assembly_code.append('    #Berechnung des Ausdrucks\n')
    assembly_code += evaluate_expression_f(assignment['expression'], variable_offsets)


    # Abhängig vom Variablentyp, speichere das Ergebnis des Ausdrucks in der lokalen Variable
    if var_type in ['integer', 'boolean']:
        # Für ganzzahlige und boolesche Typen
        assembly_code.append(f"    mov QWORD PTR [rbp-{var_offset}], rax  # Store result to {variable_name}\n")
    elif var_type == 'char':
        # Für Charakter-Typ
        assembly_code.append(f"    mov BYTE PTR [rbp-{var_offset}], al  # Store result to {variable_name}\n")
    elif var_type == 'string' or var_type == 'array':
        # Für Strings und Arrays (hier behandelt als Zeiger)
        assembly_code.append(f"    mov QWORD PTR [rbp-{var_offset}], rax  # Store pointer to {variable_name}\n")


def process_assignment_with_function_call_f(self, assignment, assembly_code, current_offset, variable_offsets):
    # Extract the variable to assign the function call result to
    target_variable = assignment['variable']
    function_call = assignment['Function_calls']

    function_name = function_call['function_name']
    parameters = function_call['Parameters']

    # Generate assembly to pass parameters to the function
    for index, param in enumerate(parameters):
        if 'variable' in param:
            param_var = param['variable']
            param_offset = get_var_offset(variable_offsets, param_var)
            if index == 0:
                assembly_code.append(f"    mov rdi, QWORD PTR [rbp-{param_offset}]  # Load {param_var} into rdi for function call\n")
            elif index == 1:
                assembly_code.append(f"    mov rsi, QWORD PTR [rbp-{param_offset}]  # Load {param_var} into rsi for function call\n")
            elif index == 2:
                assembly_code.append(f"    mov rdx, QWORD PTR [rbp-{param_offset}]  # Load {param_var} into rdx for function call\n")

    # Call the function and store the result
    assembly_code.append(f"    call {function_name}  # Call the function {function_name}\n")

    # Get the offset of the target variable to store the result
    target_var_offset = get_var_offset(variable_offsets, target_variable)

    # Store the result from rax (assuming the function returns its result in rax)
    assembly_code.append(f"    mov QWORD PTR [rbp-{target_var_offset}], rax  # Store returned value in {target_variable}\n")


