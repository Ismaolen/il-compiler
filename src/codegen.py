


import json

from logger.logger import print_status
from src.data_storage import load_data_from_json

class CodeGenerator:
    def __init__(self):
        self.ast = None
        self.assembly_code = []
        self.variables = []
        self.function_calls = []
        self.print_function_counter = 0

    def load_ast(self, input_file):
        self.ast = load_data_from_json(input_file)
        print("Semantically checked AST loaded for code generation.")

    def generate_code(self):
        self.assembly_code.append('.intel_syntax noprefix')
        self.assembly_code.append('\n.section .text')
        self.assembly_code.append('.globl _start')
        self.assembly_code.append('.extern printf')
        self.assembly_code.append('.extern exit')
        self.process_declarations(self.ast['Model'])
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

    def exit_programm(self):
        self.function_calls.append('exit_program')
        self.assembly_code.append('\nexit_program:')
        self.assembly_code.append('    mov eax, 0')
        self.assembly_code.append('    mov edi, eax          # Kopiere eax nach edi für den Exit-Codes')
        self.assembly_code.append('    call exit')
    def declare_variables(self):
        self.assembly_code.append('\n.section .data')
        self.assembly_code.append('\tbuffer: .asciz "Ergebnis: %d\\n"')
        self.assembly_code.append('\n\t'.join(self.variables))

    def append_calls(self):
        # Join the function calls with '\n\tcall ', starting with '\tcall '
        for index, function_name in enumerate(self.function_calls):
            print(function_name)
        calls_string = '\tcall ' + '\n\tcall '.join(self.function_calls)
        self.assembly_code.append(calls_string)

    def process_declarations(self, model):
        for item in model:
            if 'Declarations' in item:
                for declaration in item['Declarations']:
                    if 'variable_declaration_with_single_value_initialization' in declaration:
                        self.process_single_value_declaration(declaration['variable_declaration_with_single_value_initialization'])
                    elif 'variable_declaration_without_initialization' in declaration:
                        self.process_variable_declaration_without_initialization(declaration['variable_declaration_without_initialization'])
                    elif 'array_declaration_with_initialization' in declaration:
                        self.process_array_declaration(declaration['array_declaration_with_initialization'])
                    elif 'array_declaration_without_initialization' in declaration:
                        self.process_array_declaration_without_initialization(declaration['array_declaration_without_initialization'])
                    elif 'variable_declaration_with_arithmetic_operations' in declaration:
                        self.process_variable_declaration_with_arithmetic_operations(declaration['variable_declaration_with_arithmetic_operations'])
            if 'Statements' in item:
                for statement in item['Statements']:
                    if 'Decision_Making_Control_Statements' in statement:
                        self.process_declarations(statement['Decision_Making_Control_Statements']['Simple_if_statement']['body'])
















    def process_variable_declaration_with_arithmetic_operations(self, declaration):
        name = declaration['name']
        type = declaration['type']
        self.variables.append(f'{name}: .long 0')  # Reserviere Speicherplatz für die Variable
        expression = declaration['expression']

        # Generiere Code für die Berechnung des Ausdrucks

        self.function_calls.append(f'{name}_calc')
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








    """
    def evaluate_expression(self, expr):
        # Verarbeitung des linken Teils des Ausdrucks
        self.evaluate_mul_expr(expr['left'])
        # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Operatoren
        if 'ops' in expr and 'rights' in expr:
            for op, right in zip(expr['ops'], expr['rights']):
                # self.assembly_code.append('    push rax')
                self.evaluate_mul_expr(right)
                # self.assembly_code.append('    pop rcx')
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
                self.assembly_code.append('    mov ebx, eax')
                self.evaluate_primary(right)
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
    """


















    def process_single_value_declaration(self, decl):
        name = decl['name']
        value = decl['value']
        if 'int_value' in value:
            self.variables.append(f'{name}: .long {value["int_value"]}')
        elif 'str_value' in value:
            self.variables.append(f'{name}: .asciz "{value["str_value"]}"')
        elif 'char_value' in value:
            self.variables.append(f'{name}: .byte {value["char_value"]}')
        elif 'boolean_value' in value:
            self.variables.append(f'{name}: .byte {1 if value["boolean_value"] == "true" else 0}')

    def process_variable_declaration_without_initialization(self, decl):
        name = decl['name']
        if decl['type'] == 'integer':
            self.variables.append(f'{name}: .long 0')
        elif decl['type'] == 'char':
            self.variables.append(f'{name}: .byte 0')
        elif decl['type'] == 'boolean':
            self.variables.append(f'{name}: .byte 0')
        elif decl['type'] == 'string':
            self.variables.append(f'{name}: .asciz ""')

    def process_array_declaration(self, decl):
        name = decl['name']
        values = decl['values']
        if decl['type'] == 'integer':
            self.variables.append(f'{name}: .long ' + ', '.join(str(v['int_value']) for v in values))
        elif decl['type'] == 'string':
            self.variables.append(f'{name}: .asciz ' + ', '.join(f'"{v["str_value"]}"' for v in values))
        elif decl['type'] == 'boolean':
            self.variables.append(f'{name}: .byte ' + ', '.join(str(1 if v['boolean_value'] == 'true' else 0) for v in values))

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

    def process_statements(self, statements):
        for item in statements:
            if 'PrintStatements' in item:
                for print_statement in item['PrintStatements']:
                    self.process_print_statement(print_statement['values'])
            if 'Statements' in item:
                for statement in item['Statements']:
                    if 'Decision_Making_Control_Statements' in statement:
                        self.process_if_statement(statement['Decision_Making_Control_Statements']['Simple_if_statement'])
            if 'Assignments' in item:
                for assignment in item['Assignments']:
                    if 'single_value_assignment' in assignment:
                        self.process_single_value_assignment(assignment['single_value_assignment'])
                    elif 'assignment_with_arithmetic_operations' in assignment:
                        self.process_arithmetic_assignment(assignment['assignment_with_arithmetic_operations'])

    def process_print_statement(self, values):
        self.print_function_counter += 1
        function_name = f'print_function_{self.print_function_counter}'
        self.function_calls.append(f'{function_name}')
        self.assembly_code.append(f'\n{function_name}:')
        self.assembly_code.append('    push rbp              # Sicherung des Base-Pointers')
        for value in values:
            if 'str_value' in value:
                label_name = f'str_{self.print_function_counter}'
                self.variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
                self.assembly_code.append(f'    lea rdi, [{label_name}]')
                self.assembly_code.append('    xor eax, eax')
                self.assembly_code.append('    call printf')
            elif 'variable' in value:
                self.assembly_code.append(f'    mov esi, [{value["variable"]}]')
                self.assembly_code.append('    lea rdi, [buffer]')
                self.assembly_code.append('    xor eax, eax')
                self.assembly_code.append('    call printf')
            elif 'array' in value:
                self.assembly_code.append(f'    mov esi, [{value["array"]} + {value["index"]} * 4]')
                self.assembly_code.append('    lea rdi, [buffer]')
                self.assembly_code.append('    xor eax, eax')
                self.assembly_code.append('    call printf')
        self.assembly_code.append('    pop rbp               # Wiederherstellung des Base-Pointers')
        self.assembly_code.append('    ret')

    def process_if_statement(self, if_statement):
        value1 = if_statement['value1']['variable']
        operator = if_statement['Operators']['Equal_to']
        value2 = if_statement['value2']['variable']
        self.function_calls.append('if_statement')
        self.assembly_code.append('\nif_statement:')
        self.assembly_code.append(f'    mov eax, [{value1}]')
        self.assembly_code.append(f'    cmp eax, [{value2}]')
        if operator == '==':
            self.assembly_code.append('    jne else_part')
        self.process_statements(if_statement['body'])
        self.function_calls.append('else_part')
        self.assembly_code.append('\nelse_part:')
        self.assembly_code.append('    ret')

    def process_single_value_assignment(self, assignment):
        variable = assignment['variable']
        value = assignment['value']
        self.function_calls.append('single_value_assignment')
        self.assembly_code.append('\nsingle_value_assignment:')
        if 'int_value' in value:
            self.assembly_code.append(f'    mov [{variable}], {value["int_value"]}')
        elif 'str_value' in value:
            label_name = f'str_assign_{self.print_function_counter}'
            self.variables.append(f'{label_name}: .asciz "{value["str_value"]}"')
            self.assembly_code.append(f'    lea rsi, [{label_name}]')
            self.assembly_code.append(f'    lea rdi, [{variable}]')
            self.assembly_code.append(f'    call strcpy')
        elif 'char_value' in value:
            self.assembly_code.append(f'    mov [{variable}], {value["char_value"]}')
        elif 'boolean_value' in value:
            self.assembly_code.append(f'    mov [{variable}], {1 if value["boolean_value"] == "true" else 0}')
        self.assembly_code.append('    ret')

    def process_arithmetic_assignment(self, assignment):
        variable = assignment['variable']
        expression = assignment['expression']
        self.function_calls.append('arithmetic_assignment')
        self.assembly_code.append('\narithmetic_assignment:')
        self.assembly_code.append(f'    mov eax, [{expression["left"]["left"]["value"]["variable"]}]')
        for i, op in enumerate(expression['ops']):
            if op == '+':
                self.assembly_code.append(f'    add eax, [{expression["rights"][i]["left"]["value"]["variable"]}]')
            elif op == '-':
                self.assembly_code.append(f'    sub eax, [{expression["rights"][i]["left"]["value"]["variable"]}]')
            elif op == '*':
                self.assembly_code.append(f'    imul eax, [{expression["rights"][i]["left"]["value"]["variable"]}]')
            elif op == '/':
                self.assembly_code.append(f'    cdq')
                self.assembly_code.append(f'    idiv dword ptr [{expression["rights"][i]["left"]["value"]["variable"]}]')
        self.assembly_code.append(f'    mov [{variable}], eax')
        self.assembly_code.append('    ret')


    def save_assembly_code(self, code, output_file):
        # Open the output file in write mode.
        with open(output_file, 'w+') as file:
            # Write the generated assembly code to the file.
            file.write(code + '\n')
        # Print a message indicating where the assembly code has been saved.
        print_status(f"Assembly code saved in {output_file}", True)


