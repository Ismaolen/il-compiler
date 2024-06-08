
import json
from gettext import find

from logger.logger import print_status
from src.data_storage import load_data_from_json


# https://www.tutorialspoint.com/assembly_programmin
# https://www.tutorialspoint.com/assembly_programming/assembly_strings.htm


class CodeGenerator:
    def __init__(self):
        self.ast = None
        self.assembly_code = []
        self.variables = []
        self.call_function_in__start = []
        self.call_function_in_if_statement = []
        self.is_in_if_statement = False
        self.print_function_counter = 0
        self.single_value_assignment_counter = 0
        self.process_arithmetic_assignment_counter = 0
        self.if_statement_counter = 0


    def load_ast(self, input_file):
        self.ast = load_data_from_json(input_file)
        print("Semantically checked AST loaded for code generation.")

    def generate_code(self):
        self.assembly_code.append('.intel_syntax noprefix')
        self.assembly_code.append('\n.section .text')
        self.assembly_code.append('.globl _start')
        self.assembly_code.append('.extern printf')
        self.assembly_code.append('.extern exit')
        # self.process_declarations(self.ast['Model'])
        # self.assembly_code.append('    call main')
        # self.assembly_code.append('    call exit_program')
        # self.assembly_code.append('\nmain:')
        self.process_statements(self.ast['Model'])
        # self.assembly_code.append('    ret')
        self.exit_programm()
        self.assembly_code.append('\n_start:')
        self.append_calls()
        self.declare_variables()
        return '\n'.join(self.assembly_code)


    def is_nested_if_statements(self, statements):
        for item in statements:
            if 'Statements' in item:
                return True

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
                        self.process_if_statement \
                            (statement['Decision_Making_Control_Statements']['Simple_if_statement'])
            if 'Assignments' in item:
                for assignment in item['Assignments']:
                    if 'single_value_assignment' in assignment:
                        self.process_single_value_assignment(assignment['single_value_assignment'])
                    elif 'assignment_with_arithmetic_operations' in assignment:
                        self.process_arithmetic_assignment(assignment['assignment_with_arithmetic_operations'])




    def exit_programm(self):
        self.handel_function_calls('exit_program')
        # self.call_function_in__start.append('exit_program')
        self.assembly_code.append('\nexit_program:')
        self.assembly_code.append('    mov eax, 0')
        self.assembly_code.append('    mov edi, eax          # Kopiere eax nach edi für den Exit-Codes')
        self.assembly_code.append('    call exit')
    def declare_variables(self):
        self.assembly_code.append('\n.section .data')
        self.assembly_code.append('\tbuffer: .asciz "%d"')
        self.assembly_code.append('\tstr_buffer: .asciz "%s"')
        self.assembly_code.append('\n\t'.join(self.variables))

    def append_calls(self):
        # Join the function calls with '\n\tcall ', starting with '\tcall '
        for index, function_name in enumerate(self.call_function_in__start):
            print(function_name)
        calls_string = '\tcall ' + '\n\tcall '.join(self.call_function_in__start)
        self.assembly_code.append(calls_string)


    def process_variable_declaration_with_arithmetic_operations(self, declaration):
        name = declaration['name']
        type = declaration['type']
        self.variables.append(f'{name}: .long 0')  # Reserviere Speicherplatz für die Variable
        expression = declaration['expression']

        # Generiere Code für die Berechnung des Ausdrucks

        # self.call_function_in__start.append(f'{name}_calc')
        self.handel_function_calls(f'{name}_calc')
        self.assembly_code.append(f'\n{name}_calc:')
        self.evaluate_expression(expression)
        if type == 'integer':
            self.assembly_code.append(f'    mov [{name}], eax')
        self.assembly_code.append('    ret')











    def evaluate_expression(self, expr):
        # Verarbeitung des linken Teils des Ausdrucks
        self.evaluate_mul_expr(expr['left'])
        # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Operatoren
        if 'ops' in expr and 'rights' in expr:
            for op, right in zip(expr['ops'], expr['rights']):
                self.assembly_code.append('    push rax')  # Sichert eax auf dem Stack
                self.evaluate_mul_expr(right)
                self.assembly_code.append('    mov ecx, eax')  # Speichert das Ergebnis von right in ecx
                self.assembly_code.append('    pop rax')  # Stellt den ursprünglichen eax-Wert wieder her
                if op == '+':
                    self.assembly_code.append('    add eax, ecx')
                elif op == '-':
                    self.assembly_code.append('    sub eax, ecx')



    def evaluate_mul_expr(self, expr):
        # Verarbeitung des linken Primärs
        self.evaluate_primary(expr['left'])
        # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Multiplikationsoperatoren
        if 'ops' in expr and 'rights' in expr:
            for op, right in zip(expr['ops'], expr['rights']):
                self.assembly_code.append('    push rax')  # Sichert eax auf dem Stack
                self.evaluate_primary(right)
                self.assembly_code.append('    mov ebx, eax')  # Speichert das Ergebnis von right in ebx
                self.assembly_code.append('    pop rax')  # Stellt den ursprünglichen eax-Wert wieder her
                if op == '*':
                    self.assembly_code.append('    imul eax, ebx')
                elif op == '/':
                    self.assembly_code.append('    cdq')  # Erweitert eax zu edx:eax für Vorzeichen
                    self.assembly_code.append('    idiv ebx')


    def evaluate_primary(self, primary):
        if 'value' in primary:
            value = primary['value']
            if 'int_value' in value:
                self.assembly_code.append(f'    mov eax, {value["int_value"]}')
            elif 'variable' in value:
                self.assembly_code.append(f'    mov eax, [{value["variable"]}]')
        elif 'expression' in primary:
            self.evaluate_expression(primary['expression'])


















    def process_single_value_declaration(self, decl):
        name = decl['name']
        value = decl['value']
        if 'int_value' in value:
            self.variables.append(f'{name}: .long {value["int_value"]}')
        elif 'str_value' in value:
            self.variables.append(f'{name}: .asciz "{value["str_value"]}"')
        elif 'char_value' in value:
            # Extrahiere den Buchstaben aus den einfachen Anführungszeichen
            char = value["char_value"].strip("'")
            # Erstelle die Assembler-Direktive mit doppelten Anführungszeichen und Null-Terminator
            self.variables.append(f'{name}: .asciz "{char}"\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
            # self.variables.append(f'{name}: .asciz {value["char_value"]}\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
        elif 'boolean_value' in value:
            self.variables.append(f'{name}: .byte {1 if value["boolean_value"] == "true" else 0}')

    def process_variable_declaration_without_initialization(self, decl):
        name = decl['name']
        if decl['type'] == 'integer':
            self.variables.append(f'{name}: .long 0')
        elif decl['type'] == 'char':
            self.variables.append(f'{name}: .asciz ""')
        elif decl['type'] == 'boolean':
            self.variables.append(f'{name}: .byte 0')
        elif decl['type'] == 'string':
            self.variables.append(f'{name}: .asciz ""')

    def process_array_declaration(self, decl):
        name = decl['name']
        values = decl['values']
        if decl['type'] == 'integer':
            self.variables.append \
                (f'# .integer_array\n\t{name}: .long ' + ', '.join(str(v['int_value']) for v in values))
        elif decl['type'] == 'string':
            # Erstellt Einzelzeilen für jeden String und sammelt die Labels für das Pointer-Array
            # """
            labels = []
            for i, value in enumerate(values):
                string_label = f"{name}_{i}"
                self.variables.append(f"{string_label}: .asciz \"{value['str_value']}\"")
                labels.append(string_label)
            # Erstellt das Array von Zeigern auf die Strings
            self.variables.append(f'# .string_array\n\t{name}: .long ' + ', '.join(labels))
            # """
            # self.variables.append(f'{name}: .asciz ' + ', '.join(f'"{v["str_value"]}"' for v in values))

        elif decl['type'] == 'boolean':
            self.variables.append(f'# .boolean_array\n\t{name}: .byte ' + ', '.join
                (str(1 if v['boolean_value'] == 'true' else 0) for v in values))

    def process_array_declaration_without_initialization(self, decl):
        name = decl['name']
        size = decl['size']
        if decl['type'] == 'integer':
            self.variables.append(f'{name}: .space {size * 4}')
        elif decl['type'] == 'boolean':
            self.variables.append(f'{name}: .space {size}')
        elif decl['type'] == 'char':
            self.variables.append(f'{name}: .space {size}')
        elif decl['type'] == 'string':
            self.variables.append(f'{name}: .space {size * 4}')



    def process_print_statement(self, values):
        self.print_function_counter += 1
        function_name = f'print_function_{self.print_function_counter}'
        self.handel_function_calls(function_name)

        self.assembly_code.append(f'\n{function_name}:')
        self.assembly_code.append('    push rbp              # Sicherung des Base-Pointers')
        for index, value in enumerate(values):
            if 'str_value' in value:
                label_name = f'str_{self.print_function_counter}_{index}'
                self.variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
                self.assembly_code.append(f'    lea rdi, [{label_name}]')
                self.assembly_code.append('    xor eax, eax')
                self.assembly_code.append('    call printf')
            elif 'variable' in value:
                if self.get_variable_type(value["variable"]) == '.asciz':
                    self.assembly_code.append(f'    lea rsi, [{value["variable"]}]\t\t# Lade die Adresse des Strings in RSI')
                    self.assembly_code.append('    lea rdi, [str_buffer]')
                    self.assembly_code.append('    xor eax, eax')
                    self.assembly_code.append('    call printf')
                elif self.get_variable_type(value["variable"]) == '.byte':
                    self.assembly_code.append(f'    movzx esi, byte ptr [{value["variable"]}]\t\t# Lade die Adresse des Strings in RSI')
                    self.assembly_code.append('    lea rdi, [buffer]')
                    self.assembly_code.append('    xor eax, eax')
                    self.assembly_code.append('    call printf')
                else:
                    self.assembly_code.append(f'    mov esi, [{value["variable"]}]')
                    self.assembly_code.append('    lea rdi, [buffer]')
                    self.assembly_code.append('    xor eax, eax')
                    self.assembly_code.append('    call printf')
            elif 'array' in value:
                print(value)
                array_type = self.get_array_type(value.get('array'))
                if array_type ==  '.string_array':
                    self.assembly_code.append(f'    mov esi, [{value["array"]} + {value["index"]} * 4]')
                    self.assembly_code.append('    lea rdi, [str_buffer]')
                elif array_type ==  '.integer_array':
                    self.assembly_code.append(f'    mov esi, [{value["array"]} + {value["index"]} * 4]')
                    self.assembly_code.append('    lea rdi, [buffer]')
                elif array_type == '.boolean_array':
                    # movzx esi, byte ptr [boolean_array+3]  # Korrektes Laden des Bytes mit Zero-Extension
                    self.assembly_code.append(f'    movzx esi, byte ptr [{value["array"]} + {value["index"]}]\t\t# Korrektes Laden des Bytes mit Zero-Extension')
                    self.assembly_code.append('    lea rdi, [buffer]')
                else:
                    self.assembly_code.append(f'    mov esi, [{value["array"]} + {value["index"]} * 4]')
                    self.assembly_code.append('    lea rdi, [buffer]')
                self.assembly_code.append('    xor eax, eax')
                self.assembly_code.append('    call printf')
        self.assembly_code.append('    pop rbp               # Wiederherstellung des Base-Pointers')
        self.assembly_code.append('    ret')


    def get_array_type(self, variable_name):
        # Durchsuchen Sie alle Einträge in self.variables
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
                    elif tag_index >=0 and '# .boolean_array' in lines[tag_index]:
                        return '.boolean_array'
        raise ValueError(f"Variable '{variable_name}' not found or has no specified array type.")




    def get_variable_type(self, variable_name):
        index = self.find_variable_index(variable_name) # Index der Variablen finden
        variable_entry = self.variables[index]
        # Typ und Werte extrahieren (alles nach dem Doppelpunkt)
        type_and_values = variable_entry.split(': ')[1]
        # Nur den Typ extrahieren (erstes Wort nach dem Doppelpunkt)
        variable_type = type_and_values.split(' ')[0]
        return variable_type
    def find_variable_index(self, variable_name):
        for index, variable in enumerate(self.variables):
            # Extrahiere den Variablennamen vor dem Doppelpunkt
            name = variable.split(': ')[0]
            print(f"Checking: {name} against {variable_name}")  # Debug-Ausgabe
            if name == variable_name:
                return index
        raise ValueError(f"'{variable_name}' is not in list")



    def process_if_statement(self, if_statement):

        if self.is_nested_if_statements(if_statement['body']):
            self.if_statement_counter += 1
            function_number = f'{self.if_statement_counter}_{self.if_statement_counter}'
            self.handel_function_calls(f'if_statement_{function_number}')
        else:
            self.if_statement_counter += 1
            function_number = f'{self.if_statement_counter}'
            self.handel_function_calls(f'if_statement_{function_number}')
        self.is_in_if_statement = True
        self.process_statements(if_statement['body'])

        value1 = if_statement['value1']['variable']
        operator = if_statement['Operators']['Equal_to']
        value2 = if_statement['value2']['variable']
        # self.call_function_in__start.append('if_statement')
        self.assembly_code.append(f'\nif_statement_{function_number}:')
        self.assembly_code.append(f'    mov eax, [{value1}]')
        self.assembly_code.append(f'    cmp eax, [{value2}]')
        if operator == '==':
            self.assembly_code.append(f'    jne else_{function_number}')
        self.assembly_code.append(f'    jmp end_if_{function_number}')
        #
        #self.assembly_code.append(f'    jmp end_if')
        # self.call_function_in__start.append('else_part')
        # else
        self.assembly_code.append(f'\nelse_{function_number}:')
        self.assembly_code.append('    ret')
        # end if
        self.assembly_code.append(f'\nend_if_{function_number}:')
        self.assembly_code.append(f'    push rbp')
        for function_name in self.call_function_in_if_statement:
            self.assembly_code.append(f'    call {function_name}')
        self.call_function_in_if_statement.clear()
        self.assembly_code.append(f'    pop rbp')
        self.assembly_code.append(f'    ret')
        self.is_in_if_statement = False


    def process_if_statement3(self, if_statement):

        if self.is_nested_if_statements(if_statement['body']):
            self.if_statement_counter += 1
            function_number = f'{self.if_statement_counter}_{self.if_statement_counter}'
            self.handel_function_calls(f'if_statement_{function_number}')
        else:
            self.if_statement_counter += 1
            function_number = f'{self.if_statement_counter}'
            self.handel_function_calls(f'if_statement_{function_number}')
        self.is_in_if_statement = True
        self.process_statements(if_statement['body'])

        value1 = if_statement['value1']['variable']
        operator = if_statement['Operators']['Equal_to']
        value2 = if_statement['value2']['variable']
        # self.call_function_in__start.append('if_statement')
        self.assembly_code.append(f'\nif_statement_{function_number}:')
        self.assembly_code.append(f'    mov eax, [{value1}]')
        self.assembly_code.append(f'    cmp eax, [{value2}]')
        if operator == '==':
            self.assembly_code.append(f'    jne else_{function_number}')
        self.assembly_code.append(f'    jmp end_if_{function_number}')
        #
        #self.assembly_code.append(f'    jmp end_if')
        # self.call_function_in__start.append('else_part')
        # else
        self.assembly_code.append(f'\nelse_{function_number}:')
        self.assembly_code.append('    ret')
        # end if
        self.assembly_code.append(f'\nend_if_{function_number}:')
        self.assembly_code.append(f'    push rbp')
        for function_name in self.call_function_in_if_statement:
            self.assembly_code.append(f'    call {function_name}')
        self.call_function_in_if_statement.clear()
        self.assembly_code.append(f'    pop rbp')
        self.assembly_code.append(f'    ret')
        self.is_in_if_statement = False



    def process_if_statement2(self, if_statement):

        if self.is_nested_if_statements(if_statement['body']):
            self.if_statement_counter += 1
            function_number = f'{self.if_statement_counter}_{self.if_statement_counter}'
            self.handel_function_calls(f'if_statement_{self.if_statement_counter}_{self.if_statement_counter}')
        else:
            self.if_statement_counter += 1
            function_number = f'{self.if_statement_counter}'
            self.handel_function_calls(f'if_statement_{function_number}')
        self.is_in_if_statement = True
        self.process_statements(if_statement['body'])

        value1 = if_statement['value1']['variable']
        operator = if_statement['Operators']['Equal_to']
        value2 = if_statement['value2']['variable']
        # self.call_function_in__start.append('if_statement')
        self.assembly_code.append(f'\nif_statement_{function_number}:')
        self.assembly_code.append(f'    mov eax, [{value1}]')
        self.assembly_code.append(f'    cmp eax, [{value2}]')
        if operator == '==':
            self.assembly_code.append(f'    jne else_{function_number}')
        self.assembly_code.append(f'    jmp end_if_{function_number}')
        #
        #self.assembly_code.append(f'    jmp end_if')
        # self.call_function_in__start.append('else_part')
        # else
        self.assembly_code.append(f'\nelse_{function_number}:')
        self.assembly_code.append('    ret')
        # end if
        self.assembly_code.append(f'\nend_if_{function_number}:')
        self.assembly_code.append(f'    push rbp')
        for function_name in self.call_function_in_if_statement:
            self.assembly_code.append(f'    call {function_name}')
        self.call_function_in_if_statement.clear()
        self.assembly_code.append(f'    pop rbp')
        self.assembly_code.append(f'    ret')
        self.is_in_if_statement = False



    def process_if_statement1(self, if_statement):

        self.if_statement_counter += 1
        self.handel_function_calls(f'if_statement_{self.if_statement_counter}')
        self.is_in_if_statement = True
        self.process_statements(if_statement['body'])

        value1 = if_statement['value1']['variable']
        operator = if_statement['Operators']['Equal_to']
        value2 = if_statement['value2']['variable']
        # self.call_function_in__start.append('if_statement')
        self.assembly_code.append(f'\nif_statement_{self.if_statement_counter}:')
        self.assembly_code.append(f'    mov eax, [{value1}]')
        self.assembly_code.append(f'    cmp eax, [{value2}]')
        if operator == '==':
            self.assembly_code.append(f'    jne else_{self.if_statement_counter}')
        self.assembly_code.append(f'    jmp end_if_{self.if_statement_counter}')
        #
        #self.assembly_code.append(f'    jmp end_if')
        # self.call_function_in__start.append('else_part')
        # else
        self.assembly_code.append(f'\nelse_{self.if_statement_counter}:')
        self.assembly_code.append('    ret')
        # end if
        self.assembly_code.append(f'\nend_if_{self.if_statement_counter}:')
        self.assembly_code.append(f'    push rbp')
        for function_name in self.call_function_in_if_statement:
            self.assembly_code.append(f'    call {function_name}')
        self.call_function_in_if_statement.clear()
        self.assembly_code.append(f'    pop rbp')
        self.assembly_code.append(f'    ret')
        self.is_in_if_statement = False










    def process_single_value_assignment(self, assignment):
        self.single_value_assignment_counter += 1
        variable = assignment['variable']
        value = assignment['value']
        # self.call_function_in__start.append('single_value_assignment')
        function_name = f'single_value_assignment_{self.single_value_assignment_counter}'
        self.handel_function_calls(function_name)
        self.assembly_code.append(f'\n{function_name}:')
        if 'int_value' in value:
            self.assembly_code.append(f'    mov eax, {value["int_value"]}')
            self.assembly_code.append(f'    mov [{variable}], eax')
        elif 'str_value' in value:
            label_name = f'str_assign_{self.print_function_counter}'
            self.variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
            self.assembly_code.append(f'    lea rsi, [{label_name}]')
            self.assembly_code.append(f'    lea rdi, [{variable}]')
            self.assembly_code.append(f'    call strcpy')
        elif 'char_value' in value:
            self.assembly_code.append(f'    mov eax, {value["char_value"]}')
            self.assembly_code.append(f'    mov [{variable}], eax')
        elif 'boolean_value' in value:
            self.assembly_code.append(f'    mov eax, {1 if value["boolean_value"] == "true" else 0}')
            self.assembly_code.append(f'    mov [{variable}], eax')
        self.assembly_code.append('    ret')

    def process_arithmetic_assignment(self, assignment):
        variable = assignment['variable']
        expression = assignment['expression']
        self.process_arithmetic_assignment_counter += 1
        # self.call_function_in__start.append('arithmetic_assignment')
        self.handel_function_calls(f'{variable}_arithmetic_assignment_{self.process_arithmetic_assignment_counter}')
        self.assembly_code.append(f'\n{variable}_arithmetic_assignment_{self.process_arithmetic_assignment_counter}:')
        # self.assembly_code.append(f'    mov eax, [{expression["left"]["left"]["value"]["variable"]}]')
        self.evaluate_expression(expression)
        self.assembly_code.append(f'    mov [{variable}], eax')
        self.assembly_code.append('    ret')

    def handel_function_calls(self, function_name):
        if self.is_in_if_statement:
            self.call_function_in_if_statement.append(function_name)
        else:
            self.call_function_in__start.append(function_name)

    def save_assembly_code(self, code, output_file):
        # Open the output file in write mode.
        with open(output_file, 'w+') as file:
            # Write the generated assembly code to the file.
            file.write(code + '\n')
        # Print a message indicating where the assembly code has been saved.
        print_status(f"Assembly code saved in {output_file}", True)

