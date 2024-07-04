from logger.logger import print_status
from src.data_storage import load_data_from_json
from src.process_conditions import *

# https://www.tutorialspoint.com/assembly_programmin
# https://www.tutorialspoint.com/assembly_programming/assembly_strings.htm


class CodeGenerator:

    def __init__(self):

        self.ast = None
        self.assembly_code = []
        self.asciz_variables = []
        self.quad_variables = []
        self.byte_variables = []
        self.space_variables = []
        self.variables = []

        self.print_function_counter = 0
        self.if_statement_counter = 0

    # def handel_function_calls(self, function_name):
    # Fügt Funktionen zum aktuellen Kontext hinzu
    # self.function_calls[self.current_context].append(function_name)

    def generate_code(self):
        self.assembly_code.append('.intel_syntax noprefix')
        self.assembly_code.append('.section .text')
        self.assembly_code.append('.globl _start')
        self.assembly_code.append('.extern printf')
        self.assembly_code.append('.extern exit')
        self.add_print_functions('integer', 'buffer')
        self.add_print_functions('boolean', 'buffer')
        self.add_print_functions('string', 'str_buffer')

        self.assembly_code.append('_start:')
        self.add_pushs()
        self.process_statements(self.ast['Model'])
        self.add_pops()
        self.assembly_code.append('exit_program:')
        self.assembly_code.append('    mov rax, 0')
        self.assembly_code.append('    mov rdi, rax')
        self.assembly_code.append('    call exit')
        self.assembly_code.append('    ret')
        self.declare_variables()
        return '\n'.join(self.assembly_code)

    # def append_calls(self):
    # Funktionen, die im Hauptprogramm aufgerufen werden
    # main_calls = '\n'.join(f'    call {name}' for name in self.function_calls[0])
    # self.assembly_code.append(main_calls)

    def add_print_functions(self, type, buffer):
        self.assembly_code.append(f'\nprint_{type}:')
        self.assembly_code.append('    push rbp')
        self.assembly_code.append('    push rdi')
        self.assembly_code.append('    push rax')
        self.assembly_code.append(f'    lea rdi, [{buffer}]')
        self.assembly_code.append('    mov rax, 0     # Keine Vektorregister verwendet')
        self.assembly_code.append('    call printf')
        self.assembly_code.append('    pop rax')
        self.assembly_code.append('    pop rdi')
        self.assembly_code.append('    pop rbp')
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

            if 'Assignments' in item:
                for assignment in item['Assignments']:
                    if 'single_value_assignment' in assignment:
                        self.process_single_value_assignment(assignment['single_value_assignment'])
                    elif 'assignment_with_arithmetic_operations' in assignment:
                        self.process_arithmetic_assignment(assignment['assignment_with_arithmetic_operations'])

    def exit_program(self):
        # self.handel_function_calls('exit_program')
        self.assembly_code.append('\nexit_program:')
        self.assembly_code.append('    mov rax, 0')
        self.assembly_code.append('    mov rdi, rax          # Kopiere eax nach edi für den Exit-Codes')
        self.assembly_code.append('    call exit')

    def declare_variables(self):
        self.assembly_code.append('\n.section .data')
        self.assembly_code.append('\tbuffer: .asciz "%d"')
        self.assembly_code.append('\tstr_buffer: .asciz "%s"\n')

        if self.asciz_variables: self.asciz_variables[0] = '\t' + self.asciz_variables[0]
        self.assembly_code.append('\n\t'.join(self.asciz_variables))

        if self.quad_variables: self.quad_variables[0] = '\n\t' + self.quad_variables[0]
        self.assembly_code.append('\n\t'.join(self.quad_variables))

        if self.byte_variables: self.byte_variables[0] = '\n\t' + self.byte_variables[0]
        self.assembly_code.append('\n\t'.join(self.byte_variables))

        if self.space_variables: self.space_variables[0] = '\n\t' + self.space_variables[0]
        self.assembly_code.append('\n\t'.join(self.space_variables))

    def process_variable_declaration_with_arithmetic_operations(self, declaration):
        name = declaration['name']
        type = declaration['type']
        self.quad_variables.append(f'{name}: .quad 0')  # Reserviere Speicherplatz für die Variable
        expression = declaration['expression']

        # Generiere Code für die Berechnung des Ausdrucks

        # self.call_function_in__start.append(f'{name}_calc')
        # self.handel_function_calls(f'{name}_calc')
        self.assembly_code.append('\n#Berechnung des Ausdrucks')
        self.assembly_code.append(f'{name}_calc:')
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
                self.assembly_code.append('    push rax')  # Sichert eax auf dem Stack
                self.evaluate_mul_expr(right)
                self.assembly_code.append('    mov rcx, rax')  # Speichert das Ergebnis von right in ecx
                self.assembly_code.append('    pop rax')  # Stellt den ursprünglichen eax-Wert wieder her
                if op == '+':
                    self.assembly_code.append('    add rax, rcx')
                elif op == '-':
                    self.assembly_code.append('    sub rax, rcx')

    def evaluate_mul_expr(self, expr):
        # Verarbeitung des linken Primärs
        self.evaluate_primary(expr['left'])
        # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Multiplikationsoperatoren
        if 'ops' in expr and 'rights' in expr:
            for op, right in zip(expr['ops'], expr['rights']):
                self.assembly_code.append('    push rax')  # Sichert eax auf dem Stack
                self.evaluate_primary(right)
                self.assembly_code.append('    mov rbx, rax')  # Speichert das Ergebnis von right in ebx
                self.assembly_code.append('    pop rax')  # Stellt den ursprünglichen eax-Wert wieder her
                if op == '*':
                    self.assembly_code.append('    imul rax, rbx')
                elif op == '/':
                    # xor edx,edx/ divfür vorzeichenlose.
                    # cdq/ idiv für vorzeichenbehaftete 32-Bit / 32-Bit => 32-Bit-Division,
                    # cdq Convert Doubleword to Quadword
                    #   mov eax, 1234
                    #   mov ecx, 17
                    self.assembly_code.append(
                        '    cdq')  # EDX = signbit(EAX)  Erweitert eax zu edx:eax für vorzeichenbehaftete 32-Bit / 32-Bit => 32-Bit-Division
                    self.assembly_code.append('    idiv rbx')  # idiv  ecx             ; ebx = 1234/17     EDX = 1234%17

    def evaluate_primary(self, primary):
        if 'value' in primary:
            value = primary['value']
            if 'int_value' in value:
                self.assembly_code.append(f'    mov rax, {value["int_value"]}')
            elif 'variable' in value:
                self.assembly_code.append(f'    mov rax, [{value["variable"]}]')
        elif 'expression' in primary:
            self.evaluate_expression(primary['expression'])

    def process_single_value_declaration(self, decl):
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
            self.quad_variables.append \
                (f'# .integer_array\n\t{name}: .quad ' + ', '.join(str(v['int_value']) for v in values))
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
                self.assembly_code.append(f'\n    # Print str_value: {value["str_value"]}')
                label_name = f'str_{self.print_function_counter}_{index}'
                self.asciz_variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
                self.assembly_code.append(f'    lea rsi, [{label_name}]')
                # self.assembly_code.append('    mov rax, 0')
                self.assembly_code.append('    call print_string\n')
            elif 'variable' in value:
                var_type = self.get_variable_type(value["variable"])
                if var_type == '.asciz':
                    self.assembly_code.append(f'    # Print variable: {value["variable"]}')
                    self.assembly_code.append(
                        f'    lea rsi, [{value["variable"]}]\t\t# Lade die Adresse des Strings in RSI')
                    # self.assembly_code.append('    lea rdi, [str_buffer]')
                    # self.assembly_code.append('    mov rax, 0')
                    self.assembly_code.append('    call print_string\n')
                elif var_type == '.byte':
                    self.assembly_code.append(f'    # Print variable: {value["variable"]}')
                    self.assembly_code.append(
                        f'    movzx rsi, byte ptr [{value["variable"]}]\t\t# Lade die Adresse des Strings in RSI')
                    # self.assembly_code.append('    lea rdi, [buffer]')
                    # self.assembly_code.append('    mov rax, 0')
                    self.assembly_code.append('    call print_boolean\n')
                else:
                    self.assembly_code.append(f'    # Print variable_value: {value["variable"]}')
                    self.assembly_code.append(f'    mov rsi, [{value["variable"]}]')
                    # self.assembly_code.append('    lea rdi, [buffer]')
                    # self.assembly_code.append('    mov rax, 0')
                    self.assembly_code.append('    call print_integer\n')
            elif 'array' in value:  # TODO
                print(value)
                array_type = self.get_array_type(value.get('array'))
                if array_type == '.string_array':
                    self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["index"]} * 4]')
                    self.assembly_code.append('    lea rdi, [str_buffer]')
                elif array_type == '.integer_array':
                    self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["index"]} * 4]')
                    self.assembly_code.append('    lea rdi, [buffer]')
                elif array_type == '.boolean_array':
                    # movzx esi, byte ptr [boolean_array+3]  # Korrektes Laden des Bytes mit Zero-Extension
                    self.assembly_code.append(
                        f'    movzx esi, byte ptr [{value["array"]} + {value["index"]}]\t\t# Korrektes Laden des Bytes mit Zero-Extension')
                    self.assembly_code.append('    lea rdi, [buffer]')
                else:
                    self.assembly_code.append(f'    mov rsi, [{value["array"]} + {value["index"]} * 4]')
                    self.assembly_code.append('    lea rdi, [buffer]')
                self.assembly_code.append('    mov rax, 0')
                self.assembly_code.append('    call printf')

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
            self.assembly_code.append(f'    mov rax, {value["int_value"]}')
            self.assembly_code.append(f'    mov [{variable}], rax')
        elif 'str_value' in value:
            label_name = f'str_assign_{self.print_function_counter}'
            self.asciz_variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
            self.assembly_code.append(f'    lea rsi, [{label_name}]')
            self.assembly_code.append(f'    lea rdi, [{variable}]')
            self.assembly_code.append(f'    call strcpy')
        elif 'char_value' in value:
            self.assembly_code.append(f'    mov rax, {value["char_value"]}')
            self.assembly_code.append(f'    mov [{variable}], rax')
        elif 'boolean_value' in value:
            self.assembly_code.append(f'    mov rax, {1 if value["boolean_value"] == "true" else 0}')
            self.assembly_code.append(f'    mov [{variable}], rax')
        # self.assembly_code.append('    ret')

    def process_arithmetic_assignment(self, assignment):
        variable = assignment['variable']
        expression = assignment['expression']
        # self.process_arithmetic_assignment_counter += 1
        # self.handel_function_calls(f'{variable}_arithmetic_assignment_{self.process_arithmetic_assignment_counter}')
        # self.assembly_code.append(f'\n{variable}_arithmetic_assignment_{self.process_arithmetic_assignment_counter}:')
        # self.assembly_code.append(f'    mov eax, [{expression["left"]["left"]["value"]["variable"]}]')
        self.evaluate_expression(expression)
        self.assembly_code.append(f'    mov [{variable}], rax')
        # self.assembly_code.append('    ret')

    def process_simple_if_statement(self, statement):
        self.assembly_code.append('# Simple If Statement')
        current_if_id = self.if_statement_counter
        self.if_statement_counter += 1  # Zähler hier erhöhen

        if_body = statement.get('if_body_single_line') or statement.get('if_body_curly_braces')
        self.process_if_body(if_body, current_if_id, is_simple=True)

    def process_if_else_statement(self, statement):
        self.assembly_code.append('# If Else Statement')
        current_if_id = self.if_statement_counter
        self.if_statement_counter += 1  # Zähler hier erhöhen

        if_body = statement.get('if_body_single_line') or statement.get('if_body_curly_braces')
        self.process_if_body(if_body, current_if_id, is_if=True)

        else_body = statement.get('else_body_single_line') or statement.get('else_body_curly_braces')
        if else_body:
            self.process_if_body(else_body, current_if_id, is_else=True)

    def process_if_body(self, body, if_id, is_if=False, is_else=False, is_simple=False):
        if is_if:
            start_label = f'if_start_{if_id}'
            end_label = f'else_start_{if_id}'
            end_else_label = f'else_end_{if_id}'
        elif is_else:
            start_label = f'{"else" if is_else else "if"}_start_{if_id}'
            end_label = f'{"else" if is_else else "if"}_end_{if_id}'
        elif is_simple:
            start_label = f'{"else" if is_else else "if"}_start_{if_id}'
            end_label = f'{"else" if is_else else "if"}_end_{if_id}'

        self.assembly_code.append(f'{start_label}:')
        if is_if or is_simple:
            self.process_condition(body['condition'], end_label, f'if_body_{if_id}')

        # Inhalt des Blocks verarbeiten
        for content in body.get('body', []):
            self.assembly_code.append(f'if_body_{if_id}:')
            self.process_statements([content])
            self.assembly_code.append(f'    jmp {end_label}')



        if not is_else and not is_simple:
            if end_else_label:
                self.assembly_code.append(f'    jmp {end_else_label}')  # Springe zum Ende, um das Else zu überspringen
            else:
                self.assembly_code.append(f'    jmp {end_else_label}')  # Springe zum Ende, um das Else zu überspringen
        if not is_if:
            self.assembly_code.append(f'{end_label}:')


    def process_condition(self, condition, end_label, if_body=f'if_body_0'):
        # Beispiel zur Nutzung der verbesserten Funktion
        structured_data = traverse(condition)
        # print(structured_data)
        # self.process_conditions(structured_data, label_body=if_body, label_end=end_label)
        print(structured_data)
        assembly_output = self.generate_assembly(structured_data, label_true=if_body, label_false=end_label)
        print('\n'.join(assembly_output))
        exit(0)
        assembly_output = process_condition4(structured_data, end_label, if_body)
        self.assembly_code.append(assembly_output)

    def generate_assembly(self, expr, label_true="IF_BODY_0", label_false="IF_END_0", depth=0, is_ands_left=False):
        commands = []
        indent = "    " * depth

        if isinstance(expr, LogicalOperation):
            if expr.operator == '||':
                commands.append(f"{indent} # {expr.operator}")
                next_label = f"OR_TRUE_{depth + 1}"
                # Nur für den rechten Teil der OR-Operation wird ein neues Label gesetzt

                commands += self.generate_assembly(expr.left, label_true, next_label, depth + 1)
                commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}, {next_label}")
                commands += [f"{indent}{next_label}:"]  # Setze neues Label für den rechten Ausdruck
                # commands += [f"{indent}{next_label}:"]  # Setze neues Label für den rechten Ausdruck
                commands.append(f"{indent} # {expr.operator}")
                commands += self.generate_assembly(expr.right, label_true, label_false, depth + 1)
            elif expr.operator == '&&':
                # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")
                # Keine neuen Labels zwischen AND-Verknüpfungen, da beide Bedingungen wahr sein müssen
                commands += self.generate_assembly(expr.left, label_true, label_false, depth + 1, is_ands_left=True)
                commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")
                commands += self.generate_assembly(expr.right, label_true, label_false, depth + 1, is_ands_left=False)

        elif isinstance(expr, RelationalOperation):
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            left_value_code = process_values(expr.left, indent, 'rax')
            right_value_code = process_values(expr.right, indent, 'rbx')

            # Füge die generierten Codes für linke und rechte Werte hinzu
            commands.append(f"{indent} # left={expr.left}")
            commands.append(left_value_code)
            commands.append(f"{indent} # left={expr.right}")
            commands.append(right_value_code)

            # Füge den Vergleich und die Sprunglogik hinzu
            commands.append(f"{indent} cmp rax, rbx")
            if is_ands_left:
                commands.append(f"{indent} HABLANSADABA")
                commands.append(f"{indent} {comparison_code_revers[expr.operator]} {label_false}")
                # commands.append(f"{indent} jmp {label_true}")
            else:
                commands.append(f"{indent} {comparison_code[expr.operator]} {label_true}")
                # commands.append(f"{indent} jmp {label_false}")


        elif isinstance(expr, UnaryOperation):
            if expr.operator == '!':
                commands.append(f"\n{indent} # UnaryOperation(operator='{expr.operator}', operand={expr.operand})")
                commands.append(f"{indent} movzx rax, byte ptr [{expr.operand.variable}]")
                commands.append(f"{indent} test rax, rax")
                if is_ands_left:
                    commands.append(f"{indent} HABLANSADABA")
                    commands.append(f"{indent} jz {label_false}\t# Springt zur {label_false}, wenn boolean False ist")
                else:
                    commands.append(f"{indent} jz {label_true}\t# Springt zur label_body, wenn boolean False ist")
                # commands.append(f"{indent} jmp {label_false}")

        elif isinstance(expr, Value):
            # commands.append(process_values(expr, indent, 'rax'))
            commands.append(f"\n{indent} # Value(variable='{expr.variable}')")
            commands.append(f"{indent} movzx rax, byte ptr [{expr.variable}]")
            commands.append(f"{indent} test rax, rax ")
            if is_ands_left:
                commands.append(f"{indent} HABLANSADABA")
                commands.append(f"{indent} jz {label_false}\t# Springt zur {label_false} wenn boolean_value falsch ist")
                # commands.append(f"{indent} jmp {label_false}\t# sonst Springe zu nächsten Or_label")
            else:
                commands.append(f"{indent} jnz {label_true}\t# Springt zur {label_true} wenn boolean_value Wahr ist")
                # commands.append(f"{indent} jmp {label_false}\t# sonst Springe zu nächsten {label_false}")

        return commands

    def generate_assembly1(self, expr, current_label, label_true="IF_BODY_0", label_false="IF_END_0", depth=0):
        commands = []
        indent = "    " * depth

        if isinstance(expr, LogicalOperation):
            if expr.operator == '||':
                commands.append(f"{indent} # {expr.operator}")
                new_label = f"OR_TRUE_{depth + 1}"
                # Nur für den rechten Teil der OR-Operation wird ein neues Label gesetzt
                commands += self.generate_assembly(expr.left, current_label, label_true, new_label, depth + 1)
                commands += [f"{indent}{new_label}:"]  # Setze neues Label für den rechten Ausdruck
                commands.append(f"{indent} # {expr.operator}")
                commands += self.generate_assembly(expr.right, new_label, label_true, label_false, depth + 1)
            elif expr.operator == '&&':
                commands.append(f"{indent} # {expr.operator}, current_label={current_label}, label_false={label_false}, label_true={label_true}")
                # Keine neuen Labels zwischen AND-Verknüpfungen, da beide Bedingungen wahr sein müssen
                commands += self.generate_assembly(expr.left, current_label, current_label, label_false, depth + 1)
                commands.append(f"{indent} # {expr.operator}, current_label={current_label}, label_false={label_false}, label_true={label_true}")
                commands += self.generate_assembly(expr.right, current_label, label_true, label_false, depth + 1)

        elif isinstance(expr, RelationalOperation):
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            left_value_code = process_values(expr.left, indent, 'rax')
            right_value_code = process_values(expr.right, indent, 'rbx')

            # Füge die generierten Codes für linke und rechte Werte hinzu
            commands.append(f"{indent} # left={expr.left}")
            commands.append(left_value_code)
            commands.append(f"{indent} # left={expr.right}")
            commands.append(right_value_code)

            # Füge den Vergleich und die Sprunglogik hinzu
            commands.append(f"{indent} cmp rax, rbx")
            commands.append(f"{indent} {comparison_code[expr.operator]} {label_true}")
            commands.append(f"{indent} jmp {label_false}")

        elif isinstance(expr, UnaryOperation):
            if expr.operator == '!':
                commands.append(f"\n{indent} # UnaryOperation(operator='{expr.operator}', operand={expr.operand})")
                commands.append(f"{indent} movzx rax, byte ptr [{expr.operand.variable}]")
                commands.append(f"{indent} test rax, rax")
                commands.append(f"{indent} jz {label_true}\t# Springt zur label_body, wenn boolean False ist")
                commands.append(f"{indent} jmp {label_false}")

        elif isinstance(expr, Value):
            # commands.append(process_values(expr, indent, 'rax'))
            commands.append(f"\n{indent} # Value(variable='{expr.variable}')")
            commands.append(f"{indent} movzx rax, byte ptr [{expr.variable}]")
            commands.append(f"{indent} test rax, rax ")
            commands.append(f"{indent} jnz {label_true}\t# Springt zur if-body wenn boolean_value Wahr ist")
            commands.append(f"{indent} jmp {label_false}\t# sonst Springe zu nächsten Or_label")

        return commands

    def process_conditions(self, expression, label_body="IF_BODY_0", label_end="IF_END_0"):
        label_counter = 0
        assembly_outputs = []


        def process_or(expression, depth=0, register='rax', or_label=None):
            nonlocal label_counter
            indent = '    ' * depth


            #elif isinstance(expression, BinaryOperation):
            #    print(f"{indent}BinaryOperation(operator='{expression.operator}')")
            #    process_or(expression.left, depth + 1, register='rax')
            #    process_or(expression.right, depth + 1, register='rbx')

            if isinstance(expression, LogicalOperation):
                or_label_id = ""

                #print(expression)
                if expression.operator == '||':
                    # print(expression.operator)
                    print(f"{indent}LogicalOperation(operator='{expression.operator}')")
                    label_counter += 1
                    or_label_id = f"or_label_{label_counter}"
                    # print(f"{indent}{or_label_id}'")
                    if isinstance(expression.left, Value):
                        # process_or(expression.left, depth + 1)
                        # print(f"{indent * (depth + 1)} {expression.left}")
                        print(f"{indent * (depth + 1)} label_{label_counter}:")
                        print(f"{indent * (depth + 1)} movzx rax, byte ptr [{expression.left.variable}]")
                        print(f"{indent * (depth + 1)} test rax, rax ")
                        print(f"{indent * (depth + 1)} jnz {label_body}\t# Springt zur if-body wenn boolean_value Wahr ist")
                        print(f"{indent * (depth + 1)} jmp label_{label_counter}\t# sonst Springe zu nächsten Or_label")
                    else:
                        print(f"{indent * (depth + 1)}", expression.left)
                        print(f"{indent}{expression.left.operator}")
                        process_or(expression.left, depth + 1, or_label=label_counter)

                    if isinstance(expression.right, Value):
                        # print(f"{indent * (depth + 1)}", expression.right)
                        # process_or(expression.right, depth + 1)
                        print(f"{indent * (depth + 1)} label_{label_counter}:")
                        print(f"{indent * (depth + 1)} movzx rax, byte ptr [{expression.right.variable}]")
                        print(f"{indent * (depth + 1)} test rax, rax")
                        print(f"{indent * (depth + 1)} jnz {label_body}\t# Springt zur if-body wenn boolean_value Wahr ist")
                        print(f"{indent * (depth + 1)} jmp label_{label_counter}\t# sonst Springe zu nächsten Or")
                    else:
                        print(f"{indent * (depth + 1)}", expression.right)
                        print(f"{indent}{expression.right.operator}")
                        process_or(expression.right, depth + 1, or_label=or_label_id)

                    # print(f"{indent}{label_counter}")

            elif isinstance(expression, Value):
                process_value(expression, indent, register)

            elif isinstance(expression, UnaryOperation):

                print(f"{indent}UnaryOperation(operator='{expression.operator}')")
                print(f"{indent}label_{label_counter}:")

                # process_or(expression.operand, depth + 1)
                print(f"{indent * (depth + 1)} movzx rax, byte ptr [{expression.operand.variable}]")
                print(f"{indent * (depth + 1)} test rax, rax")
                print(f"{indent * (depth + 1)} jz {label_body} # Springt zur label_body, wenn boolean False ist")
                print(f"{indent * (depth + 1)} jmp label_{label_counter}")
                # process_or(expression.operand, depth + 1)

            elif isinstance(expression, ArithmeticOperation):
                print(f"{indent}ArithmeticOperation(operator='{expression.operator}')")
                process_or(expression.left, depth + 1, register='rax')
                process_or(expression.right, depth + 1, register='rbx')
            elif isinstance(expression, RelationalOperation):
                print(f"{indent}RelationalOperation(operator='{expression.operator}')")
                print(f"{indent}label_{label_counter}:")
                process_or(expression.left, depth + 1, register='rax')
                process_or(expression.right, depth + 1, register='rbx')
                print(f"{indent} cmp rax, rbx")
                print(f"{indent} jne {label_body}")
                print(f"{indent} jmp label_{label_counter}")

        def process_and(expression, depth=0, register='rax', or_label='default'):
            # nonlocal or_label_id
            nonlocal label_counter
            indent = '    ' * depth
            if isinstance(expression, Value):
                process_value(expression, indent, register)

            elif isinstance(expression, BinaryOperation):
                print(f"{indent}BinaryOperation(operator='{expression.operator}')")
                process_and(expression.left, depth + 1, register='rax')
                process_and(expression.right, depth + 1, register='rbx')

            elif isinstance(expression, LogicalOperation):
                or_label_id = ""
                #if expression.operator == '||':
                # print(f"{indent}LogicalOperation(operator='{expression.operator}')")
                #    label_counter += 1
                #    or_label_id = f"or_label_{label_counter}"
                # print(f"{indent}{or_label_id}'")
                #    process_and(expression.left, depth + 1, or_label=or_label_id)
                # print(f"{indent}{or_label_id}'")
                #    process_and(expression.right, depth + 1, or_label=or_label_id)
                if expression.operator == '||':
                    process_and(expression.left, depth + 1, or_label=or_label_id)
                    process_and(expression.right, depth + 1, or_label=or_label_id)
                if expression.operator == '&&':
                    print(f"{indent}LogicalOperation(operator='{expression.operator}')")
                    print(f"{indent} jne {or_label}")
                    process_and(expression.left, depth + 1, or_label=or_label_id)
                    print(f"{indent} jne {or_label_id}'")
                    process_and(expression.right, depth + 1, or_label=or_label_id)


                # print_expression(expression.right, depth + 1, or_label=or_label_id)
                # print(f'{indent}{expression.operator}')
            elif isinstance(expression, UnaryOperation):
                print(f"{indent}UnaryOperation(operator='{expression.operator}')")
                process_and(expression.operand, depth + 1)
            elif isinstance(expression, ArithmeticOperation):
                print(f"{indent}ArithmeticOperation(operator='{expression.operator}')")
                process_and(expression.left, depth + 1)
                process_and(expression.right, depth + 1)
            elif isinstance(expression, RelationalOperation):
                print(f"{indent}RelationalOperation(operator='{expression.operator}')")
                process_and(expression.left, depth + 1, register='rax')
                process_and(expression.right, depth + 1, register='rbx')
                print(f"{indent} cmp rax, rbx")
                print(f"{indent} jne {or_label}")

        # process_or(expression)
        process_or(expression)
        #print("\n\n\n\n")
        exit(0)
        process_and(expression)
















    def process_condition33(self, condition: dict, end_label):
        # print(condition)
        # condition = condition.get('condition')
        # print(condition.get('left'))
        # for i in condition:
        # print(condition.items())
        self.deep_search(condition, 0)























    def deep_search1(self, condition, register, indent=0):
        indent_space = '_ ' * indent  # Erzeuge die entsprechende Anzahl von Einrückungen
        if isinstance(condition, dict):
            #if(self.has_right_node(condition)):
            #    print("Ja, ich habe eine right knoten")
            #else:
            #    print("Nein, ich habe keine right knoten")
            for key, value in condition.items():
                if isinstance(value, dict):

                    print(f"{indent_space} {key.capitalize()}:")
                    # if key.capitalize() == 'Left'

                    self.deep_search1(value, 'rax', indent + 1)
                elif isinstance(value, list):
                    if key == 'operator':
                        print(f"{indent_space} {key.capitalize()}: {', '.join(value)}")
                        print(f"    {self.get_jump_instruction2(', '.join(value))} end_label")

                    else:
                        print(f"{indent_space} {key.capitalize()}:")
                    for item in value:
                        self.deep_search1(item, 'rax', indent + 1)
                else:
                    if key == 'variable':
                        print(f"{indent_space} {key.capitalize()}: {value}")
                        print(f'    mov rax, [{value}]')
                        # self.assembly_code.append(f'    mov rax, [{}]')
                    elif key == 'int_value':
                        print(f"{indent_space} {key.capitalize()}: {value}")
                        print(f'    mov rax, {value}')

        elif isinstance(condition, list):
            for item in condition:
                self.deep_search1(item, 'rax', indent)


    def get_jump_instruction2(self, operator):
        instructions = {
            '==': 'jne',
            '!=': 'je',
            '<': 'jge',
            '>': 'jle',
            '<=': 'jg',
            '>=': 'jl',
            '&&': 'je',
            '||': 'jne'
        }
        return instructions.get(operator, 'jmp')










    def process_condition1(self, condition, end_label="if_end_0", depth=0):
        indent = '    ' * depth
        print(f"{indent}Starting condition processing at depth {depth}.")

        if 'left' in condition:
            print(f"{indent}Processing left part of condition...")
            self.process_condition(condition['left'], end_label, depth + 1)

        if 'value' in condition:
            if 'variable' in condition['value']:
                print(f"{indent}Loading variable '{condition['value']['variable']}' into rax.")
                self.assembly_code.append(f"    mov rax, [{condition['value']['variable']}]")
            elif 'int_value' in condition['value']:
                print(f"{indent}Loading integer value '{condition['value']['int_value']}' into rax.")
                self.assembly_code.append(f"    mov rax, {condition['value']['int_value']}")

        if 'rights' in condition:
            if 'value' in condition['rights'][0]:
                if 'variable' in condition['rights'][0]['value']:
                    right_var = condition['rights'][0]['value']['variable']
                    print(f"{indent}Loading right value '{right_var}' into rbx for comparison.")
                    self.assembly_code.append(f"    mov rbx, [{right_var}]")
                elif 'int_value' in condition['rights'][0]['value']:
                    right_int = condition['rights'][0]['value']['int_value']
                    print(f"{indent}Loading integer value '{right_int}' into rbx for comparison.")
                    self.assembly_code.append(f"    mov rbx, {right_int}")
                self.assembly_code.append(f"    cmp rax, rbx")

        if 'operator' in condition:
            operator = condition['operator'][0]
            print(f"{indent}Operator '{operator}' detected, setting up control flow.")
            if operator == '==':
                self.assembly_code.append(f"    je {end_label}")
            elif operator == '!=':
                self.assembly_code.append(f"    jne {end_label}")
            elif operator == '&&':
                self.assembly_code.append(f"    test rax, rax")
                self.assembly_code.append(f"    je {end_label}")
            elif operator == '||':
                next_label = f"label_{self.if_statement_counter}"
                self.if_statement_counter += 1
                self.assembly_code.append(f"    test rax, rax")
                self.assembly_code.append(f"    jne {next_label}")
                self.assembly_code.append(f"{next_label}:")

        print(f"{indent}Ending condition processing at depth {depth}.")













    def has_right_node(self, node):
        """
        Überprüft rekursiv, ob ein Knoten im AST eine "rights" Node hat.

        Args:
        node (dict): Der zu überprüfende Knoten im AST.

        Returns:
        bool: True, wenn der Knoten eine "rights" Node enthält, sonst False.
        """
        if 'rights' in node:
            return True  # Direkte Überprüfung, ob "rights" im aktuellen Knoten existiert
        for key, value in node.items():
            if isinstance(value, dict):
                # Rekursiver Aufruf für verschachtelte Dictionaries
                if self.has_right_node(value):
                    return True
            elif isinstance(value, list):
                # Durchlaufe jedes Element der Liste, wenn es Dictionaries enthalten könnte
                for item in value:
                    if isinstance(item, dict) and self.has_right_node(item):
                        return True
        return False  # Keine "rights" Node gefunden

    def deep_search3(self, condition, indent=0):
        indent_space = '_ ' * indent  # Erzeuge die entsprechende Anzahl von Einrückungen
        if isinstance(condition, dict):
            for key, value in condition.items():
                if isinstance(value, dict):
                    print(f"{indent_space} {key.capitalize()}:")
                    self.deep_search(value, indent + 1)
                elif isinstance(value, list):
                    if key == 'operator':
                        print(f"{indent_space} {key.capitalize()}: {value}")
                    else:
                        print(f"{indent_space} {key.capitalize()}:")
                    for item in value:
                        self.deep_search(item, indent + 1)
                else:
                    if key == 'variable' or key == 'int_value':
                        print(f"{indent_space} {key.capitalize()}: {value}")
                    # elif key == 'operator':
                    #    print(f"{indent_space}    Operators: {', '.join(value)}")
        elif isinstance(condition, list):
            for item in condition:
                self.deep_search(item, indent)

    def deep_search2(self, condition, end_label, indent=0):
        if isinstance(condition, dict):
            # Überprüfe jede Eigenschaft im Dictionary
            for key, value in condition.items():
                if key in ['left', 'right']:  # Für 'left' und 'right' spezielle Einrückung vornehmen
                    print('    ' * indent + key.capitalize() + ':')
                    # Erhöhe die Einrückung für die untergeordneten Elemente
                    self.deep_search(value, end_label, indent + 1)
                elif key == 'operator':  # Direkte Ausgabe der Operatoren auf der aktuellen Ebene
                    print('    ' * indent + f"Operators: {', '.join(value)}")
                else:
                    # Für Werte direkt unter 'left' oder 'right'
                    if key == 'value':
                        if 'variable' in value:
                            print('    ' * (indent + 1) + f"Variable: {value['variable']}")
                        elif 'int_value' in value:
                            print('    ' * (indent + 1) + f"Int_value: {value['int_value']}")
                    if isinstance(value, (dict, list)):  # Falls der Wert ein weiteres Dictionary oder Liste ist
                        self.deep_search(value, end_label, indent + 1)
        elif isinstance(condition, list):
            # Behandle Listen, die mehr Bedingungen oder Operatoren enthalten können
            for item in condition:
                self.deep_search(item, end_label, indent)

    def deep_search1(self, condition, end_label):
        if isinstance(condition, dict):
            # Überprüfe jede Eigenschaft im Dictionary
            for key, value in condition.items():
                if key == 'operator':  # Prüfe, ob der aktuelle Schlüssel 'operator' ist
                    print(f"Operators: {', '.join(value)}")  # Gebe alle Operatoren aus
                # Rekursiver Aufruf, falls es ein verschachteltes Dictionary oder eine Liste ist
                if isinstance(value, dict):
                    self.deep_search(value, end_label)
                elif isinstance(value, list):
                    # Behandle Listen, die mehr Bedingungen oder Operatoren enthalten können
                    for item in value:
                        self.deep_search(item, end_label)
                else:
                    # Prüfe spezielle Schlüssel und gib relevante Daten aus
                    if key == 'variable' or key == 'int_value':
                        print(f"{key.capitalize()}: {value}")

    def get_jump_instruction1(self, operator, end_label):
        # Liefert die passende Sprunganweisung basierend auf dem Operator
        return {
            '==': f'jne {end_label}',  # Springe, wenn nicht gleich
            '!=': f'je {end_label}',  # Springe, wenn gleich
            '<': f'jge {end_label}',  # Springe, wenn nicht kleiner
            '>': f'jle {end_label}',  # Springe, wenn nicht größer
            '<=': f'jg {end_label}',  # Springe, wenn größer
            '>=': f'jl {end_label}',  # Springe, wenn kleiner
            '&&': f'je {end_label}',  # Springe bei Wahrheit (linker Operand wahr und rechter wird überprüft)
            '||': f'jne {end_label}'  # Springe, wenn einer der Operanden wahr ist
        }.get(operator, f'jmp {end_label}')

    '''
    def process_condition(self, condition, end_label):
        # Tiefes Durchsuchen, um auf den innersten Teil der Bedingung zu reagieren
        if 'logical' in condition:
            self.process_unary_expression(condition, end_label)
        elif 'ops' in condition and 'left' in condition:
            self.process_logical_expression(condition, end_label)
        elif 'value' in condition:
            self.process_primary_expression(condition, end_label)
        else:
            # Für jede andere mögliche Struktur rekursiv durchgehen
            self.deep_search(condition, end_label)

    def deep_search(self, condition, end_label):
        if isinstance(condition, dict):
            for key, value in condition.items():
                if isinstance(value, dict):
                    # Rekursiver Aufruf für jedes Dictionary
                    self.process_condition(value, end_label)
                elif isinstance(value, list):
                    # Liste könnte weitere Bedingungen oder Ausdrücke enthalten
                    for item in value:
                        if isinstance(item, dict):
                            self.deep_search(item, end_label)

    def process_unary_expression(self, expression, end_label):
        inner_condition = expression['condition']
        self.process_condition(inner_condition, end_label)
        if expression['logical'] == '!':
            self.assembly_code.append('    xor rax, 1  # Logical NOT')
            self.assembly_code.append(f'    test rax, rax')
            self.assembly_code.append(f'    je {end_label}')
        elif expression['logical'] == '-':
            self.assembly_code.append('    neg rax  # Unary minus')

    def process_logical_expression(self, expression, end_label):
        left_condition = expression['left']
        self.process_condition(left_condition, end_label)
        for op, right in zip(expression.get('ops', []), expression.get('rights', [])):
            if op == '&&':
                self.assembly_code.append(f'    jne {end_label}')
            elif op == '||':
                continue_label = f"continue_{len(self.assembly_code)}"
                self.assembly_code.append(f'    je {continue_label}')
                self.process_condition(right, end_label)
                self.assembly_code.append(f'{continue_label}:')

    def process_primary_expression(self, expression, end_label):
        if 'variable' in expression['value']:
            self.assembly_code.append(f'    mov rax, [{expression["value"]["variable"]}]')
        elif 'int_value' in expression['value']:
            self.assembly_code.append(f'    mov rax, {expression["value"]["int_value"]}')
        self.assembly_code.append(f'    cmp rax, 0')
        self.assembly_code.append(f'    je {end_label}')
    '''

    def process_condition1(self, condition, end_label):
        # Den Schlüssel und den Wert aus dem Operators-Dictionary holen
        operator_key, operator_value = next(iter(condition["Operators"].items()))

        self.assembly_code.append(f'    mov rax, [{condition["value1"]["variable"]}]')
        self.assembly_code.append(f'    mov rbx, [{condition["value2"]["variable"]}]')
        self.assembly_code.append(f'    cmp rax, rbx')

        # Verarbeiten Sie den Operator dynamisch
        if operator_value == "==":
            self.assembly_code.append(f'    jne {end_label} # Springt, wenn Bedingung NICHT erfüllt ist')
        elif operator_value == "!=":
            self.assembly_code.append(f'    je {end_label} # Springt, wenn Bedingung NICHT erfüllt ist')

        # Erweitern Sie diese Logik um weitere Vergleichsoperatoren
        # Beispiel für 'größer als'
        elif operator_value == ">":
            self.assembly_code.append(f'    jle {end_label} # Springt, wenn Bedingung NICHT erfüllt ist')
        elif operator_value == "<":
            self.assembly_code.append(f'    jge {end_label} # Springt, wenn Bedingung NICHT erfüllt ist')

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
        self.assembly_code.append('    push rbp')
        self.assembly_code.append('    mov rbp, rsp')
        self.assembly_code.append('    sub rsp, 16   # Stack auf 16-Byte-Grenze ausrichten')
        self.assembly_code.append('    push rbx')
        self.assembly_code.append('    push r11')
        self.assembly_code.append('    push r12')
        self.assembly_code.append('    push r13')
        self.assembly_code.append('    push r14')
        self.assembly_code.append('    push r15')
        self.assembly_code.append('    push rax')
        self.assembly_code.append('    push rcx')
        self.assembly_code.append('    push rdi')

    def add_pops(self):
        self.assembly_code.append('\nepilog:')
        self.assembly_code.append('    pop rdi')
        self.assembly_code.append('    pop rcx')
        self.assembly_code.append('    pop rax')
        self.assembly_code.append('    pop r15')
        self.assembly_code.append('    pop r14')
        self.assembly_code.append('    pop r13')
        self.assembly_code.append('    pop r12')
        self.assembly_code.append('    pop r11')
        self.assembly_code.append('    pop rbx')
        self.assembly_code.append('    mov rsp, rbp')
        self.assembly_code.append('    pop rbp\n')
