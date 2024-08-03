from logger.logger import print_status
from src.codegen_helper.functions.offset import get_var_offset, get_var_type, calc_var_offsets, Offset


def value_to_memory(assembly_code: list, var_name: str, value: dict, variable_offsets: dict):

    offset = get_var_offset(variable_offsets, var_name)

    if 'int_value' in value:
        # Behandlung von ganzzahligen Literalen
        assembly_code.append(f"    # Assign integer: {value['int_value']} to {var_name}: [rbp-{offset}]\n")
        assembly_code.append(f"    mov QWORD PTR [rbp-{offset}], {value['int_value']}\n\n")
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
        assembly_code.append(f"    mov rax, QWORD PTR [rbp-{source_offset}]  # Lädt eine 32-bit Ganzzahl\n")
        assembly_code.append(f"    mov QWORD PTR [rbp-{destination_offset}], rax  # Speichert eine 32-bit Ganzzahl\n")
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