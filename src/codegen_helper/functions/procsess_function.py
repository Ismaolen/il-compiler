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

def process_function(self, function_ast):
    # Der erzeugte Assembly-Code für die Funktion
    assembly_code = []

    variable_offsets = {
        'start': {'offset': 0, 'type': 'initial'}
    }
    current_offset = Offset(0)

    assembly_code.append(f"\n.globl {function_ast['name']}\n")


    assembly_code.append(f"{function_ast['name']}:\n")
    assembly_code.append("    # Prolog für Stack Frame Setup\n")
    if function_ast['name'] == "main":
        self.assembly_code.append("\t# main function\n\tcall main\n")
        assembly_code.append("    push rbp\n    mov rbp, rsp\n    sub rsp, 64\n\n")
    else: assembly_code.append("    push rbp\n    mov rbp, rsp\n    sub rsp, 32\n\n")

    if 'Parameters' in function_ast:
        setup_parameters(assembly_code, function_ast['Parameters'], current_offset, variable_offsets)

    # Verarbeitung der Deklarationen und Initialisierungen
    for item in function_ast["function_body"]:
        if "Declarations" in item:
            process_dec_f(item,assembly_code, current_offset, variable_offsets)
        elif 'PrintStatements' in item:
            self.process_print_f(item, assembly_code, variable_offsets)
        elif 'Statements' in item:
            process_statement_f(item, assembly_code, variable_offsets)

    assembly_code.append("    mov rsp, rbp\n    pop rbp\n")

    # Epilog für Stack Frame Abbau
    assembly_code.append("    ret\n")

    print("".join(assembly_code))
    return assembly_code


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

def value_to_memory(assembly_code: list, var_name: str, value: dict, variable_offsets: dict):

    offset = get_var_offset(variable_offsets, var_name)

    if 'int_value' in value:
        # Behandlung von ganzzahligen Literalen
        assembly_code.append(f"    # Assign integer: {value['int_value']} to {var_name}: [rbp-{offset}]\n")
        assembly_code.append(f"    mov DWORD PTR [rbp-{offset}], {value['int_value']}\n\n")
    elif 'boolean_value' in value:
        # Behandlung von Boolean-Literalen (angenommen als 0 oder 1)
        bool_val = 1 if value['boolean_value'] == 'true' else 0
        assembly_code.append(f"    # Assign boolean_value: {bool_val} to {var_name}: [rbp-{offset}]\n")
        assembly_code.append(f"    mov BYTE PTR [rbp-{offset}], {bool_val}\n\n")
    elif 'char_value' in value:
        # Behandlung von Char-Literalen
        chr_val = value.get('char_value').strip("'")
        assembly_code.append(f"    # Assign char: {chr_val} to {var_name}\n")
        assembly_code.append(f"    mov BYTE PTR [rbp-{offset}], {ord(chr_val)} \t# Assign char: {chr_val} to {var_name}\n\n")
    elif 'str_value' in value:
        # Behandlung von String-Literalen
        string_label = value['str_value']  # Annahme: str_value ist ein Label zu einem String Literal
        assembly_code.append(f"    # Assign str_value: {string_label} to {var_name}: [rbp-{offset}]\n")
        assembly_code.append(f"    lea rax, [{string_label}]\n")
        assembly_code.append(f"    mov [rbp-{offset}], rax \t# Initialize {var_name}\n\n")





def register_to_memory(assembly_code, variable_offsets, destination_var, source_reg):
    """
    Generate assembly code for moving data from a register to a memory location.
    :param assembly_code: List where assembly instructions will be appended.
    :param destination_var: The variable name where the data will be stored.
    :param source_reg: The register from which the data will be moved.
    :param variable_offsets: Dictionary containing variable names and their offsets from base pointer.
    """
    # Get the offset for the destination variable
    dest_offset = get_var_offset(variable_offsets, destination_var)

    # Generate the assembly instruction
    type = get_var_type(variable_offsets, destination_var)
    if type in ['integer', 'array', 'string']:
        size_prefix = 'QWORD'
        command = 'mov'
    elif type == 'boolean' or type == 'char':
        size_prefix = 'BYTE'
        command = 'movzx'
    else:
        raise ValueError(f"Unsupported type for memory operation: {type}")

    # Create the MOV instruction
    assembly_code.append(f"    {command} {size_prefix} PTR [rbp-{dest_offset}], {source_reg}  # Move data from {source_reg} to {destination_var}\n")


def memory_to_register(assembly_code, variable_offsets, source_var, destination_reg):
    """
    Generate assembly code for moving data from a memory location to a register.
    :param assembly_code: List where assembly instructions will be appended.
    :param source_var: The variable name from which the data will be read.
    :param destination_reg: The register to which the data will be moved.
    :param variable_offsets: Dictionary containing variable names and their offsets from base pointer.
    """
    # Get the offset and type for the source variable
    src_offset = get_var_offset(variable_offsets, source_var)
    type = get_var_type(variable_offsets, source_var)

    # Determine the size prefix based on the type of the variable
    if type in ['integer', 'array', 'string']:
        size_prefix = 'QWORD'
        command = 'mov'

    elif type == 'boolean' or type == 'char':
        size_prefix = 'BYTE'
        command = 'movzx'

    else:
        raise ValueError(f"Unsupported type for memory operation: {type}")

    # Create the MOV instruction to load from memory to register
    assembly_code.append(f"    {command} {destination_reg}, {size_prefix} PTR [rbp-{src_offset}]  # Load data from {source_var} into {destination_reg}\n")


def memory_to_memory(assembly_code: list, variable_offsets: dict, source_var: str, destination_var: str):
    """
    Erzeugt Assembly-Code für das Bewegen von Daten zwischen zwei Speicherorten
    unter Verwendung des passenden Datentyps.
    """
    data_type =  get_var_type(variable_offsets, source_var)
    source_offset = get_var_offset(variable_offsets, source_var)
    destination_offset = get_var_offset(variable_offsets, destination_var)
    if data_type in ['char', 'boolean']:
        assembly_code.append(f"    movzx rax, BYTE PTR [rbp-{source_offset}]  # Lädt ein Byte\n")
        assembly_code.append(f"    mov BYTE PTR [rbp-{destination_offset}], al     # Speichert ein Byte\n")
    elif data_type == 'integer':
        assembly_code.append(f"    mov eax, DWORD PTR [rbp-{source_offset}]  # Lädt eine 32-bit Ganzzahl\n")
        assembly_code.append(f"    mov DWORD PTR [rbp-{destination_offset}], eax  # Speichert eine 32-bit Ganzzahl\n")
    elif data_type in ['pointer', 'string', 'array', 'long']:
        assembly_code.append(f"    mov rax, QWORD PTR [rbp-{source_offset}]  # Lädt 64-bit Daten\n")
        assembly_code.append(f"    mov QWORD PTR [rbp-{destination_offset}], rax  # Speichert 64-bit Daten\n")
    else:
        raise ValueError("Unsupported data type for memory-to-memory transfer")








def setup_parameters(assembly_code, parameters, current_offset: Offset, variable_offsets: dict):
    registers = ["rdi", "rsi", "rdx", "rcx", "r8", "r9"]  # Die üblichen Parameterregister
    register_index = 0

    for param in parameters:
        param = param["variable_parameter"]
        calc_var_offsets(param["type"], param["name"], current_offset, variable_offsets)

        # Zuordnen der Parameter zu den Registern oder zum Stack
        if register_index < len(registers):
            # Parameter in Register speichern
            reg = registers[register_index]
            destination_var = param['name']
            register_to_memory(assembly_code, variable_offsets, destination_var=param['name'], source_reg=reg)
            # variable_offsets[param['name']] = current_offset
            register_index += 1

        else:
            # Wenn mehr als sechs Parameter, dann weiter im Stack
            # Später #TODO
            print_status("Declare Parameters", Exception(f"More than 6 Parameters"))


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


def evaluate_expression_f(expr, variable_offsets: dict, expression_code=None):
    # Verarbeitung des linken Teils des Ausdrucks
    expression_code = []
    evaluate_mul_expr_f(expr['left'], variable_offsets, expression_code)

    # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Operatoren
    if 'ops' in expr and 'rights' in expr:
        for op, right in zip(expr['ops'], expr['rights']):
            expression_code.append('    push rax\n')  # Sichert rax auf dem Stack
            evaluate_mul_expr_f(right, variable_offsets, expression_code)
            expression_code.append('    mov rcx, rax\n')  # Speichert das Ergebnis von right in rcx
            expression_code.append('    pop rax\n')  # Stellt den ursprünglichen rax-Wert wieder her
            if op == '+':
                expression_code.append('    add rax, rcx\n')
            elif op == '-':
                expression_code.append('    sub rax, rcx\n')
    return expression_code


def evaluate_mul_expr_f(expr, variable_offsets: dict, expression_code: list):
    # Verarbeitung des linken Primärs
    evaluate_primary_f(expr['left'], variable_offsets, expression_code)
    # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Multiplikationsoperatoren
    if 'ops' in expr and 'rights' in expr:
        for op, right in zip(expr['ops'], expr['rights']):
            expression_code.append('    push rax\n')  # Sichert eax auf dem Stack
            evaluate_primary_f(right, variable_offsets, expression_code)
            expression_code.append('    mov rbx, rax\n')  # Speichert das Ergebnis von right in ebx
            expression_code.append('    pop rax\n')  # Stellt den ursprünglichen eax-Wert wieder her
            if op == '*':
                expression_code.append('    imul rax, rbx\n')
            elif op == '/':
                expression_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                expression_code.append('    idiv rbx\n')  # Dividiert rdx:rax durch rbx, Ergebnis in rax, Rest in rdx
                # idiv  ecx             ; ebx = 1234/17     EDX = 1234%17
            elif op == '%':
                # Bereite für die Modulo-Operation vor: wie bei Division, aber interessiert nur der Rest
                expression_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                expression_code.append('    idiv rbx\n')  # Dividiert rdx:rax durch rbx
                expression_code.append('    mov rax, rdx\n')  # Bewege den Rest (rdx) zurück nach rax


def evaluate_primary_f(primary, variable_offsets: dict, expression_code: list):
    if 'value' in primary:
        value = primary['value']
        if 'int_value' in value:
            expression_code.append(f'    mov rax, {value["int_value"]}\n')
        elif 'variable' in value:
            var_name = value['variable']
            offset = get_var_offset(variable_offsets, var_name)
            expression_code.append(f'    mov rax, [rbp-{offset}]\n')
        elif 'array' in value:
            if "index" in value and str(value["index"]).isdigit():
                expression_code.append(f'    mov rdx, [{value["array"]} + {value["index"]} * 8]\n')
                expression_code.append(f'    mov rax, [rdx]\n')
            else:
                expression_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                expression_code.append(f'    mov r11, [{value["array"]} + rdx * 8]\n')
                expression_code.append(f'    mov rax, [r11]\n')
    elif 'expression' in primary:
        evaluate_expression_f(primary['expression'], variable_offsets, expression_code)


def process_print_f(self, item: dict, assembly_code: list,variable_offsets: dict):
    for print_statement in item['PrintStatements']:
        values = print_statement['values']
        self.print_function_counter += 1
        for index, value in enumerate(values):
            if 'str_value' in value:
                assembly_code.append(f'    # Print str_value: {value["str_value"]}\n')
                label_name = f'str_{self.print_function_counter}_{index}'
                self.asciz_variables.append(f'{label_name}: .string "{value["str_value"]}"')
                assembly_code.append(f'    lea rdi, [{label_name}]\n')
            if 'variable' in value:
                memory_to_register(assembly_code, variable_offsets, source_var=value["variable"], destination_reg='rsi')

        assembly_code.append(f'    mov rax, 0	\t# Keine Vektorregister verwendet\n')
        assembly_code.append('    call printf\n\n')


# Wert zu Speicher: Erfüll
#                                   mov dword ptr [rbp-8], 10  # Speichert den Wert 10 an der Adresse rbp-8
    # Register zu Speicher: Erfüllt
    #                                   mov [rbp-8], rax  # Speichert den Wert in rax an der Adresse rbp-8
    # Speicher zu Register: Erfüll
    #                                   mov rax, [rbp-8]  # Lädt den Wert von der Adresse rbp-8 in rax

# Speicher zu Speicher: Erfüllt
#                                   mov rax, [rbp-12]  # Zwischenschritt, Wert von rbp-12 nach rax laden
#                                   mov [rbp-8], rax   # Wert von rax nach rbp-8 speichern




# Register zu Register:
#                                   mov rax, rbx  # Kopiert den Wert von rbx nach rax

# Wert zu Register:
#                                   mov rax, 5  # Weist dem Register rax den Wert 5 zu



#                                   mov [rbp-8], rax   # Wert von rax nach rbp-8 speichern
# Register-Offset zu Register:
#                                   mov rax, [rbx+4]  # Lädt den Wert von der Adresse rbx+4 in rax

# Register zu Register-Offset:
                                    # mov [rbx+4], rax  # Speichert den Wert von rax an der Adresse rbx+4

# Wert zu Register-Offset:
                                    # mov dword ptr [rbx+4], 15  # Speichert den Wert 15 an der Adresse rbx+4

def process_statement_f(item: dict, assembly_code: list,variable_offsets: dict):
    # Verarbeitung von Statements
    for statement in item["Statements"]:

        if "Return" in statement:
            if "variable" in statement["Return"]["value"]:
                return_var = statement["Return"]["value"]["variable"]
                offset = get_var_offset(variable_offsets, return_var)
                assembly_code.append(f"    mov rdi, [rbp-{offset}]\n")
                assembly_code.append(f"    mov rdi, [rbp-{offset}]\n")
            elif "int_value" in statement["Return"]["value"]:
                return_var = statement["Return"]["value"]["int_value"]
                assembly_code.append(f"    mov rdi, {return_var}\n")

        elif 'Function_calls' in statement:
            function_ast = statement['Function_calls']
            if 'Parameters' in function_ast:
                assign_value_to_func_params(assembly_code, function_ast['Parameters'], variable_offsets)

            assembly_code.append(f'    call {function_ast["function_name"]}\n')


def process_dec_f(item: dict, assembly_code: list, current_offset: Offset, variable_offsets: dict):
    for declaration in item["Declarations"]:

        if "variable_declaration_with_single_value_initialization" in declaration:
            var_dec = declaration["variable_declaration_with_single_value_initialization"]
            calc_var_offsets(var_dec["type"], var_dec["name"], current_offset, variable_offsets)
            if 'variable' in var_dec["value"]:
                memory_to_memory(assembly_code, variable_offsets, source_var=var_dec["value"]['variable'], destination_var=var_dec["name"])
            else:
                value_to_memory(assembly_code, var_dec["name"], var_dec["value"], variable_offsets)

        elif "variable_declaration_with_arithmetic_operations" in declaration:
            arith_dec = declaration['variable_declaration_with_arithmetic_operations']

            calc_var_offsets(arith_dec['type'], arith_dec['name'], current_offset, variable_offsets)

            assembly_code.append('    #Berechnung des Ausdrucks\n')
            assembly_code += evaluate_expression_f(arith_dec['expression'], variable_offsets)

            register_to_memory(assembly_code, variable_offsets, destination_var=arith_dec["name"], source_reg='rax')

        elif "variable_declaration_with_function_call" in declaration:
            # TODO with parameter
            call_dec = declaration['variable_declaration_with_function_call']
            if 'Parameters' in call_dec["Function_calls"]:
                assign_value_to_func_params(assembly_code, call_dec["Function_calls"]['Parameters'], variable_offsets)


            assembly_code.append(f'    call {call_dec["Function_calls"]["function_name"]}\n\n')
            calc_var_offsets(call_dec['type'], call_dec['name'], current_offset, variable_offsets)

            assembly_code.append(f"    # Assign values from function parameter:\n")
            register_to_memory(assembly_code, variable_offsets, destination_var=call_dec["name"], source_reg='rdi')
