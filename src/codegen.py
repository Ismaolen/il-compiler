from logger.logger import print_status
from src.codegen_helper.process_value import *
from src.codegen_helper.traverse_condition import *
from src.data_storage import load_data_from_json
from src.codegen_helper.process_condition import *


# https://www.tutorialspoint.com/assembly_programmin
# https://www.tutorialspoint.com/assembly_programming/assembly_strings.htm


class CodeGenerator:

    def __init__(self):

        self.while_end_labels = []
        self.ast = None
        self.assembly_code = []
        self.asciz_variables = []
        self.quad_variables = []
        self.byte_variables = []
        self.space_variables = []
        self.variables = []

        self.print_function_counter = 0
        self.if_statement_counter = 0
        self.while_loop_statement_counter = 0

    # def handel_function_calls(self, function_name):
    # Fügt Funktionen zum aktuellen Kontext hinzu
    # self.function_calls[self.current_context].append(function_name)
    process_values = process_values
    process_conditions = process_conditions
    process_assembly_output = process_assembly_output
    evaluate_primary_condition = evaluate_primary_condition
    evaluate_arithmetic_expr = evaluate_arithmetic_expr

    def generate_code(self):
        self.assembly_code.append('\n.intel_syntax noprefix\n')
        self.assembly_code.append('.section .text\n')
        self.assembly_code.append('.globl _start\n')
        self.assembly_code.append('.extern printf\n')
        self.assembly_code.append('.extern exit\n')
        self.add_print_functions('integer', 'buffer')
        self.add_print_functions('boolean', 'buffer')
        self.add_print_functions('string', 'str_buffer')

        self.assembly_code.append('_start:')
        self.add_pushs()
        self.process_statements(self.ast['Model'])
        self.add_pops()
        self.assembly_code.append('exit_program:\n')
        self.assembly_code.append('    mov rax, 0\n')
        self.assembly_code.append('    mov rdi, rax\n')
        self.assembly_code.append('    call exit\n')
        self.assembly_code.append('    ret\n')
        self.declare_variables()
        return ''.join(self.assembly_code)

    # def append_calls(self):
    # Funktionen, die im Hauptprogramm aufgerufen werden
    # main_calls = '\n'.join(f'    call {name}' for name in self.function_calls[0])
    # self.assembly_code.append(main_calls)

    def add_print_functions(self, type, buffer):
        self.assembly_code.append(f'\nprint_{type}:')
        self.assembly_code.append('    push rbp\n')
        self.assembly_code.append('    push rdi\n')
        self.assembly_code.append('    push rax\n')
        self.assembly_code.append(f'    lea rdi, [{buffer}]\n')
        self.assembly_code.append('    mov rax, 0\t# Keine Vektorregister verwendet\n')
        self.assembly_code.append('    call printf\n')
        self.assembly_code.append('    pop rax\n')
        self.assembly_code.append('    pop rdi\n')
        self.assembly_code.append('    pop rbp\n')
        self.assembly_code.append('    ret\n')

    def process_statements(self, statements):
        for item in statements:
            if 'Declarations' in item:
                for declaration in item['Declarations']:
                    if 'variable_declaration_with_single_value_initialization' in declaration:
                        self.process_single_value_declaration \
                            (declaration['variable_declaration_with_single_value_initialization'])
                    elif 'variable_declaration_without_initialization' in declaration:
                        self.process_variable_declaration_without_initialization \
                            (declaration['variable_declaration_without_initialization'])
                    elif 'array_declaration_with_initialization' in declaration:
                        self.process_array_declaration(declaration['array_declaration_with_initialization'])
                    elif 'array_declaration_without_initialization' in declaration:
                        self.process_array_declaration_without_initialization \
                            (declaration['array_declaration_without_initialization'])
                    elif 'variable_declaration_with_arithmetic_operations' in declaration:
                        self.process_variable_declaration_with_arithmetic_operations \
                            (declaration['variable_declaration_with_arithmetic_operations'])

            if 'PrintStatements' in item:
                for print_statement in item['PrintStatements']:
                    self.process_print_statement(print_statement['values'])
            if 'Statements' in item:
                for statement in item['Statements']:
                    if 'Decision_Making_Control_Statements' in statement:
                        if 'Simple_if_statement' in statement['Decision_Making_Control_Statements']:
                            self.process_simple_if_statement(
                                statement['Decision_Making_Control_Statements']['Simple_if_statement'])
                        elif 'If_else_statement' in statement['Decision_Making_Control_Statements']:
                            self.process_if_else_statement(
                                statement['Decision_Making_Control_Statements']['If_else_statement'])

                    elif 'Loop_Control_Statements' in statement:
                        if 'While_Loop_curly_braces' in statement['Loop_Control_Statements']:
                            self.process_while_loop_curly_braces(
                                statement['Loop_Control_Statements']['While_Loop_curly_braces'])

                        elif 'While_Loop_single_line' in statement['While_Loop_single_line']:
                            self.process_while_loop_single_line(
                                statement['Loop_Control_Statements']['While_Loop_single_line'])
                    elif 'Jump_statements' in statement:
                        if 'break_statement' in statement['Jump_statements']:
                            self.process_jump_break_statement(statement['Jump_statements']['break_statement'])



            if 'Assignments' in item:
                for assignment in item['Assignments']:
                    if 'single_value_assignment' in assignment:
                        self.process_single_value_assignment(assignment['single_value_assignment'])
                    elif 'assignment_with_arithmetic_operations' in assignment:
                        self.process_arithmetic_assignment(assignment['assignment_with_arithmetic_operations'])
                    elif 'array_assignment_with_arithmetic_operations' in assignment:
                        self.process_array_assignment_with_arithmetic_operations(
                            assignment['array_assignment_with_arithmetic_operations'])

    def exit_program(self):
        # self.handel_function_calls('exit_program')
        self.assembly_code.append('\nexit_program:\n')
        self.assembly_code.append('    mov rax, 0\n')
        self.assembly_code.append('    mov rdi, rax          # Kopiere eax nach edi für den Exit-Codes\n')
        self.assembly_code.append('    call exit\n')

    def declare_variables(self):
        self.assembly_code.append('\n\n.section .data\n\n')
        self.assembly_code.append('\tbuffer: .asciz "%d"\n')
        self.assembly_code.append('\tstr_buffer: .asciz "%s"\n')

        if self.asciz_variables: self.asciz_variables[0] = '\n\n\t# .Asciz Variables\n\t' + self.asciz_variables[0]
        self.assembly_code.append('\n\t'.join(self.asciz_variables))

        if self.quad_variables: self.quad_variables[0] = '\n\n\t# .Quad Variables\n\t' + self.quad_variables[0]
        self.assembly_code.append('\n\t'.join(self.quad_variables))

        if self.byte_variables: self.byte_variables[0] = '\n\n\t# .Byte Variables\n\t' + self.byte_variables[0]
        self.assembly_code.append('\n\t'.join(self.byte_variables))

        if self.space_variables: self.space_variables[0] = '\n\t# .Space Variables\n\t' + self.space_variables[0]
        self.assembly_code.append('\n\t'.join(self.space_variables))

    def process_variable_declaration_with_arithmetic_operations(self, declaration):
        name = declaration['name']
        type = declaration['type']
        self.quad_variables.append(f'{name}: .quad 0')  # Reserviere Speicherplatz für die Variable
        expression = declaration['expression']

        # Generiere Code für die Berechnung des Ausdrucks

        # self.call_function_in__start.append(f'{name}_calc')
        # self.handel_function_calls(f'{name}_calc')
        self.assembly_code.append('\n#Berechnung des Ausdrucks\n')
        self.assembly_code.append(f'{name}_calc:\n')
        self.evaluate_expression(expression)
        if type == 'integer':
            self.assembly_code.append(f'    mov [{name}], rax\n')
        # self.assembly_code.append('    ret')

    def evaluate_expression(self, expr):
        # Verarbeitung des linken Teils des Ausdrucks
        self.evaluate_mul_expr(expr['left'])
        # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Operatoren
        if 'ops' in expr and 'rights' in expr:
            for op, right in zip(expr['ops'], expr['rights']):
                self.assembly_code.append('    push rax\n')  # Sichert rax auf dem Stack
                self.evaluate_mul_expr(right)
                self.assembly_code.append('    mov rcx, rax\n')  # Speichert das Ergebnis von right in rcx
                self.assembly_code.append('    pop rax\n')  # Stellt den ursprünglichen rax-Wert wieder her
                if op == '+':
                    self.assembly_code.append('    add rax, rcx\n')
                elif op == '-':
                    self.assembly_code.append('    sub rax, rcx\n')

    def evaluate_mul_expr(self, expr):
        # Verarbeitung des linken Primärs
        self.evaluate_primary(expr['left'])
        # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Multiplikationsoperatoren
        if 'ops' in expr and 'rights' in expr:
            for op, right in zip(expr['ops'], expr['rights']):
                self.assembly_code.append('    push rax\n')  # Sichert eax auf dem Stack
                self.evaluate_primary(right)
                self.assembly_code.append('    mov rbx, rax\n')  # Speichert das Ergebnis von right in ebx
                self.assembly_code.append('    pop rax\n')  # Stellt den ursprünglichen eax-Wert wieder her
                if op == '*':
                    self.assembly_code.append('    imul rax, rbx\n')
                elif op == '/':
                    # xor edx,edx/ divfür vorzeichenlose.
                    # cdq/ idiv für vorzeichenbehaftete 32-Bit / 32-Bit => 32-Bit-Division,
                    # cdq Convert Doubleword to Quadword
                    #   mov eax, 1234
                    #   mov ecx, 17
                    # EDX = signbit(EAX)  Erweitert eax zu edx:eax für vorzeichenbehaftete 32-Bit / 32-Bit => 32-Bit-Division
                    # self.assembly_code.append('    cdq\n')
                    # CDQ (Convert Doubleword to Quadword): Diese Instruktion wird in 32-Bit-Architekturen verwendet.
                    # CQO (Convert Quadword to Octoword):Diese Instruktion wird in 64-Bit-Architekturen verwendet.
                    # Bereite Division vor: erweitere eax zu rdx:rax für eine vorzeichenbehaftete Division
                    self.assembly_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                    self.assembly_code.append(
                        '    idiv rbx\n')  # Dividiert rdx:rax durch rbx, Ergebnis in rax, Rest in rdx
                    # idiv  ecx             ; ebx = 1234/17     EDX = 1234%17
                elif op == '%':
                    # Bereite für die Modulo-Operation vor: wie bei Division, aber interessiert nur der Rest
                    self.assembly_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                    self.assembly_code.append('    idiv rbx\n')  # Dividiert rdx:rax durch rbx
                    self.assembly_code.append('    mov rax, rdx\n')  # Bewege den Rest (rdx) zurück nach rax

    def evaluate_primary(self, primary):
        if 'value' in primary:
            value = primary['value']
            if 'int_value' in value:
                self.assembly_code.append(f'    mov rax, {value["int_value"]}\n')
            elif 'variable' in value:
                self.assembly_code.append(f'    mov rax, [{value["variable"]}]\n')

            elif 'array' in value:
                if "index" in value and str(value["index"]).isdigit():
                    self.assembly_code.append(f'    mov rdx, [{value["array"]} + {value["index"]} * 8]\n')
                    self.assembly_code.append(f'    mov rax, [rdx]\n')
                else:
                    self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                    self.assembly_code.append(f'    mov r11, [{value["array"]} + rdx * 8]\n')
                    self.assembly_code.append(f'    mov rax, [r11]\n')
        elif 'expression' in primary:
            self.evaluate_expression(primary['expression'])

    def process_single_value_declaration(self, decl):
        """
        name = decl['name']
        value = decl['value']
        if 'int_value' in value:
            self.quad_variables.append(f'{name}: .quad {value["int_value"]}')
        elif 'str_value' in value:
            self.asciz_variables.append(f'{name}: .asciz "{value["str_value"]}"')
        elif 'char_value' in value:
            # Extrahiere den Buchstaben aus den einfachen Anführungszeichen
            char = value["char_value"].strip("'")
            # Erstelle die Assembler-Direktive mit doppelten Anführungszeichen und Null-Terminator

            self.asciz_variables.append(
                f'{name}: .asciz "{char}"\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
            # self.variables.append(f'{name}: .asciz {value["char_value"]}\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
        elif 'boolean_value' in value:
            self.byte_variables.append(f'{name}: .byte {1 if value["boolean_value"] == "true" else 0}')
        """
        name = decl['name']
        value = decl['value']
        if decl['type'] == 'integer' and 'int_value' in value:
            self.quad_variables.append(f'{name}: .quad {value["int_value"]}')
        elif decl['type'] == 'integer' and 'variable' in value:
            self.quad_variables.append(f'{name}: .quad 0')
            self.assembly_code.append(f'    mov r12, [{value["variable"]}]\n')
            self.assembly_code.append(f'    mov [{name}], r12\n')
        # TODO: Handle declaration with a variable assignment
        elif decl['type'] == 'string' and 'str_value' in value:
            self.asciz_variables.append(f'{name}: .asciz "{value["str_value"]}"')
        elif decl['type'] == 'char' and 'char_value' in value:
            # Extrahiere den Buchstaben aus den einfachen Anführungszeichen
            char = value["char_value"].strip("'")
            # Erstelle die Assembler-Direktive mit doppelten Anführungszeichen und Null-Terminator
            self.asciz_variables.append(
                f'{name}: .asciz "{char}"\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
            # self.variables.append(f'{name}: .asciz {value["char_value"]}\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
        elif decl['type'] == 'boolean' and 'boolean_value' in value:
            self.byte_variables.append(f'{name}: .byte {1 if value["boolean_value"] == "true" else 0}')

    def process_variable_declaration_without_initialization(self, decl):
        name = decl['name']
        if decl['type'] == 'integer':
            self.quad_variables.append(f'{name}: .quad 0')
        elif decl['type'] == 'char' or decl['type'] == 'string':
            self.asciz_variables.append(f'{name}: .asciz ""')
        elif decl['type'] == 'boolean':
            self.byte_variables.append(f'{name}: .byte 0')

    def process_array_declaration(self, decl):
        name = decl['name']
        values = decl['values']

        if decl['type'] == 'integer':
            unique_variables = []
            for index, value in enumerate(values):
                if 'int_value' in value:
                    var_name = f"value{name}_{index + 1}"
                    self.quad_variables.append(f"{var_name}: .quad {value['int_value']}")
                    unique_variables.append(var_name)
                elif 'variable' in value:
                    unique_variables.append(value['variable'])
            self.quad_variables.append(f"# .integer_array\n\t{name}: .quad " + ', '.join(unique_variables))
        #    self.quad_variables.append(
        #        f'# .integer_array\n\t{name}: .quad ' + ', '.join(
        #            str(v['int_value']) if 'int_value' in v else str(v['variable']) for v in values
        #        ))
        elif decl['type'] == 'string':
            # Erstellt Einzelzeilen für jeden String und sammelt die Labels für das Pointer-Array
            # """
            labels = []
            for i, value in enumerate(values):
                string_label = f"{name}_{i}"
                self.asciz_variables.append(f"{string_label}: .asciz \"{value['str_value']}\"")
                labels.append(string_label)
            # Erstellt das Array von Zeigern auf die Strings
            self.quad_variables.append(f'# .string_array\n\t{name}: .quad ' + ', '.join(labels))
            # """
            # self.variables.append(f'{name}: .asciz ' + ', '.join(f'"{v["str_value"]}"' for v in values))

        elif decl['type'] == 'boolean':
            self.byte_variables.append(f'# .boolean_array\n\t{name}: .byte ' + ', '.join
            (str(1 if v['boolean_value'] == 'true' else 0) for v in values))

    def process_array_declaration_without_initialization(self, decl):
        name = decl['name']
        size = decl['size']
        if decl['type'] == 'integer':
            self.space_variables.append(f'{name}: .space {size * 4}')
        elif decl['type'] == 'boolean':
            self.space_variables.append(f'{name}: .space {size}')
        elif decl['type'] == 'char':
            self.space_variables.append(f'{name}: .space {size}')
        elif decl['type'] == 'string':
            self.space_variables.append(f'{name}: .space {size * 4}')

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
                    self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["index"]} * 8]\n')
                    self.assembly_code.append('    call print_string\n\n')
                elif array_type == '.integer_array':


                    if "index" in value and str(value["index"]).isdigit():
                        self.assembly_code.append(f'    mov rax, [{value["array"]} + {value["index"]} * 8]\n')
                        self.assembly_code.append(f'    mov rsi, [rax]\n')
                    else:
                        self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                        self.assembly_code.append(f'    mov rcx, [{value["array"]} + rdx * 8]\n')
                        self.assembly_code.append(f'    mov rsi, [rcx]\n')
                    self.assembly_code.append('    call print_integer\n\n')
                elif array_type == '.boolean_array':
                    if "index" in value and str(value["index"]).isdigit():
                        self.assembly_code.append(
                            f'    movzx rsi, byte ptr [{value["array"]} + {value["index"]}]'
                            f'\t\t# Laden des Bytes mit Zero-Extension\n')
                    else:
                        print(f"\n\n\n{value}\n\n\n\n")
                        self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n\t')
                        self.assembly_code.append(f'    movzx rsi, byte ptr [{value["array"]} + rdx]\n\t')
                    self.assembly_code.append('    call print_boolean\n\n')
                else:
                    self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["index"]} * 8]\n')
                    self.assembly_code.append('    call print_string\n\n')

    def get_array_type(self, variable_name):  # TODO to handel specific types of variables

        # Durchsuchen Sie alle Einträge in self.variables
        self.variables = self.asciz_variables + self.byte_variables + self.quad_variables + self.space_variables
        for variable in self.variables:
            # Reinige den Eintrag von zusätzlichen Leerzeichen und teile ihn in Zeilen
            lines = variable.strip().split('\n')
            for line in lines:
                if variable_name in line:
                    # Suche in den vorherigen Zeilen nach dem Typ-Tag
                    tag_index = lines.index(line) - 1
                    if tag_index >= 0 and '# .string_array' in lines[tag_index]:
                        return '.string_array'
                    elif tag_index >= 0 and '# .integer_array' in lines[tag_index]:
                        return '.integer_array'
                    elif tag_index >= 0 and '# .boolean_array' in lines[tag_index]:
                        return '.boolean_array'
        raise ValueError(f"Variable '{variable_name}' not found or has no specified array type.")

    def get_variable_type(self, variable_name):
        self.variables = self.asciz_variables + self.byte_variables + self.quad_variables + self.space_variables
        index = self.find_variable_index(variable_name)  # Index der Variablen finden
        variable_entry = self.variables[index]
        # Typ und Werte extrahieren (alles nach dem Doppelpunkt)
        type_and_values = variable_entry.split(': ')[1]
        # Nur den Typ extrahieren (erstes Wort nach dem Doppelpunkt)
        variable_type = type_and_values.split(' ')[0]
        return variable_type

    def find_variable_index(self, variable_name):
        self.variables = self.asciz_variables + self.byte_variables + self.quad_variables + self.space_variables
        for index, variable in enumerate(self.variables):
            # Extrahiere den Variablennamen vor dem Doppelpunkt
            name = variable.split(': ')[0]
            print(f"Checking: {name} against {variable_name}")  # Debug-Ausgabe
            if name == variable_name:
                return index
        raise ValueError(f"'{variable_name}' is not in list")

    def process_single_value_assignment(self, assignment):
        # self.single_value_assignment_counter += 1
        variable = assignment['variable']
        value = assignment['value']
        # self.call_function_in__start.append('single_value_assignment')
        # function_name = f'single_value_assignment_{self.single_value_assignment_counter}'
        # self.handel_function_calls(function_name)
        # self.assembly_code.append(f'\n{function_name}:')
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
        # self.assembly_code.append('    ret')

    def process_arithmetic_assignment(self, assignment):
        variable = assignment['variable']
        expression = assignment['expression']
        self.evaluate_expression(expression)
        self.assembly_code.append(f'    mov [{variable}], rax\n')

    def process_array_assignment_with_arithmetic_operations(self, assignment):
        expression = assignment['expression']
        self.evaluate_expression(expression)

        if "index" in assignment and str(assignment["index"]).isdigit():
            self.assembly_code.append(f'    mov r11, [{assignment["array"]} + {assignment["index"]} * 8]\n')
            self.assembly_code.append(f'    mov [r11], rax\n')
        else:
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
        pass

    def process_simple_if_statement(self, statement):
        self.assembly_code.append('\n# Simple If Statement')
        current_if_id = self.if_statement_counter
        self.if_statement_counter += 1  # Zähler hier erhöhen

        if_body = statement.get('if_body_single_line') or statement.get('if_body_curly_braces')
        self.process_simple_if_body(if_body, current_if_id)

    def process_if_else_statement(self, statement):
        self.assembly_code.append('\n# If Else Statement')
        current_if_id = self.if_statement_counter
        self.if_statement_counter += 1  # Zähler hier erhöhen

        if_body = statement.get('if_body_single_line') or statement.get('if_body_curly_braces')
        self.process_if_else_body(if_body, current_if_id, is_if_body=True)

        else_body = statement.get('else_body_single_line') or statement.get('else_body_curly_braces')
        if else_body:
            self.process_if_else_body(else_body, current_if_id, is_else_body=True)

    def process_simple_if_body(self, body, if_id):
        start_label = f'if_start_{if_id}'
        body_label = f'if_body_{if_id}'
        end_label = f'if_end_{if_id}'

        self.assembly_code.append(f'\n{start_label}:\n')
        self.process_statement_condition(body['condition'], body_label, end_label, if_id)

        self.assembly_code.append(f'\n{body_label}:\n')
        # Inhalt des Blocks verarbeiten
        for content in body.get('body', []):
            self.process_statements([content])
        self.assembly_code.append(f'\n{end_label}:\n')

    def process_if_else_body(self, body, if_id, is_if_body=False, is_else_body=False):
        '''
            if_start
                condition
                erfüllt: springe if_body
                nicht erfüllt: springe else_start
            if_body:
                print x
                springe else_end
            else_start
                print y
            else_end
        '''
        start_label, body_label, end_label, end_else_label = "", "", "", ""
        if is_if_body:
            start_label = f'if_start_{if_id}'
            body_label = f'if_body_{if_id}'
            end_label = f'else_start_{if_id}'
            end_else_label = f'else_end_{if_id}'
        elif is_else_body:
            start_label = f'else_start_{if_id}'
            end_label = f'else_end_{if_id}'

        self.assembly_code.append(f'\n{start_label}:\n')
        if is_if_body:
            self.process_statement_condition(body['condition'], body_label, end_label, if_id)

        if is_if_body:
            self.assembly_code.append(f'\n{body_label}:\n')
        # Inhalt des Blocks verarbeiten
        for content in body.get('body', []):
            self.process_statements([content])

        if is_if_body:
            self.assembly_code.append(f'    jmp {end_else_label}\n')
        # elif is_else_body:
        #        self.assembly_code.append(f'    jmp {end_label}')  # Springe zum Ende, um das Else zu überspringen

        if is_else_body:
            self.assembly_code.append(f'\n{end_label}:\n')

    def process_while_loop_curly_braces(self, while_ast):
        """
        while_start_id:
            condition
                true:   springe zur while_body_id
                false:  springe zur while_end_id
        while_body_id:
            statements
        jmp while_start_id
        end_label:
        :param param:
        :return:
        """
        self.assembly_code.append('\n# While-Loop Statement')
        current_if_id = self.while_loop_statement_counter
        self.while_loop_statement_counter += 1  # Zähler hier erhöhen
        while_start_label = f"while_start_{current_if_id}"
        while_body_label = f"while_body_{current_if_id}"
        while_end_label = f"while_end_{current_if_id}"
        self.while_end_labels.append(while_end_label)
        self.assembly_code.append(f'\n{while_start_label}:\n')
        self.process_statement_condition(while_ast['condition'], while_body_label, while_end_label, current_if_id)

        self.assembly_code.append(f'\n{while_body_label}:\n')

        # Inhalt des Blocks verarbeiten
        for content in while_ast.get('body', []):
            self.process_statements([content])
        self.assembly_code.append(f'\tjmp {while_start_label}\n')
        self.assembly_code.append(f'\n{while_end_label}:\n')
        pass

    def process_while_loop_single_line(self, param):
        pass

    def process_jump_break_statement(self, param):
        self.assembly_code.append(f"\t# break_statement\n")
        self.assembly_code.append(f"\tjmp while_end_{self.while_loop_statement_counter - 1}\n")
        # pass
    def process_statement_condition(self, condition, body_label, end_label, if_id):
        structured_data = traverse(condition)
        assembly_output = self.process_conditions(structured_data, label_true=body_label, label_false=end_label,
                                                  if_id=if_id)
        formatted_assembly_condition = self.process_assembly_output(assembly_output, body_label, end_label)
        self.assembly_code = self.assembly_code + formatted_assembly_condition

    def save_assembly_code(self, code, output_file):
        # Open the output file in write mode.
        with open(output_file, 'w+') as file:
            # Write the generated assembly code to the file.
            file.write(code + '\n')
        # Print a message indicating where the assembly code has been saved.
        print_status(f"Assembly code saved in {output_file}", True)

    def load_ast(self, input_file):
        self.ast = load_data_from_json(input_file)
        print("Semantically checked AST loaded for code generation.")

    def add_pushs(self):
        self.assembly_code.append('    push rbp\n')
        self.assembly_code.append('    mov rbp, rsp\n')
        self.assembly_code.append('    sub rsp, 16   # Stack auf 16-Byte-Grenze ausrichten\n')
        self.assembly_code.append('    push rbx\n')
        self.assembly_code.append('    push r11\n')
        self.assembly_code.append('    push r12\n')
        self.assembly_code.append('    push r13\n')
        self.assembly_code.append('    push r14\n')
        self.assembly_code.append('    push r15\n')
        self.assembly_code.append('    push rax\n')
        self.assembly_code.append('    push rcx\n')
        self.assembly_code.append('    push rdi\n\n')

    def add_pops(self):
        self.assembly_code.append('\n\nepilog:\n')
        self.assembly_code.append('    pop rdi\n')
        self.assembly_code.append('    pop rcx\n')
        self.assembly_code.append('    pop rax\n')
        self.assembly_code.append('    pop r15\n')
        self.assembly_code.append('    pop r14\n')
        self.assembly_code.append('    pop r13\n')
        self.assembly_code.append('    pop r12\n')
        self.assembly_code.append('    pop r11\n')
        self.assembly_code.append('    pop rbx\n')
        self.assembly_code.append('    mov rsp, rbp\n')
        self.assembly_code.append('    pop rbp\n\n')


