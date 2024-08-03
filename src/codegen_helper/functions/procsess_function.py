
from logger.logger import print_status
from src.codegen_helper.functions.assign import assign_value_to_func_params
from src.codegen_helper.functions.expr import evaluate_expression_f
from src.codegen_helper.functions.if_statement import process_simple_if_statement_f, process_if_else_statement_f
from src.codegen_helper.functions.offset import Offset, get_var_offset, calc_var_offsets
from src.codegen_helper.functions.registers import memory_to_register, value_to_memory, memory_to_memory, \
    register_to_memory, setup_parameters

def process_function(self, function_ast):
    # Der erzeugte Assembly-Code für die Funktion
    # self.if_statement_counter_f = 0
    # self.loop_statement_counter_f = 0
    # self.loop_end_labels_f = []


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


    self.process_statements_function_f(function_ast["function_body"], assembly_code, current_offset, variable_offsets)



    assembly_code.append("    mov rsp, rbp\n    pop rbp\n")

    # Epilog für Stack Frame Abbau
    assembly_code.append("    ret\n")

    print("".join(assembly_code))
    return assembly_code







def process_statements_function_f(self, function_body: dict, assembly_code: list, current_offset: Offset, variable_offsets: dict):
    # Verarbeitung der Deklarationen und Initialisierungen
    for item in function_body:
        print(variable_offsets)
        # exit(0)
        if "Declarations" in item:
            process_dec_f(item,assembly_code, current_offset, variable_offsets)
        elif 'PrintStatements' in item:
            self.process_print_f(item, assembly_code, variable_offsets)
        elif 'Statements' in item:
            self.process_statement_f(item, assembly_code, variable_offsets, current_offset)


        elif 'Assignments' in item:
            print(variable_offsets)
            self.assignment_f(item, assembly_code, current_offset, variable_offsets)



def assignment_f(self, item, assembly_code, current_offset, variable_offsets):
    for assignment in item['Assignments']:
        if 'single_value_assignment' in assignment:
            self.process_single_value_assignment_f(assignment['single_value_assignment'], assembly_code, current_offset, variable_offsets)
        elif 'assignment_with_arithmetic_operations' in assignment:
            self.process_arithmetic_assignment_f(assignment['assignment_with_arithmetic_operations'], assembly_code, current_offset, variable_offsets)
        elif 'variable_assignment_with_function_call' in assignment:
            self.process_assignment_with_function_call_f(assignment['variable_assignment_with_function_call'], assembly_code, current_offset, variable_offsets)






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







def process_statement_f(self, item: dict, assembly_code: list,variable_offsets: dict, current_offset: Offset):
    # Verarbeitung von Statements
    for statement in item["Statements"]:

        if 'Decision_Making_Control_Statements' in statement:
            if 'Simple_if_statement' in statement['Decision_Making_Control_Statements']:
                self.process_simple_if_statement_f(assembly_code, statement['Decision_Making_Control_Statements']['Simple_if_statement'], variable_offsets, current_offset)
            elif 'If_else_statement' in statement['Decision_Making_Control_Statements']:
                self.process_if_else_statement_f(assembly_code, statement['Decision_Making_Control_Statements']['If_else_statement'], variable_offsets, current_offset)

        elif 'Loop_Control_Statements' in statement:
            if 'While_Loop_curly_braces' in statement['Loop_Control_Statements']:
                self.process_while_loop_curly_braces_f(assembly_code, statement['Loop_Control_Statements']['While_Loop_curly_braces'], variable_offsets, current_offset)


        elif 'Return' in statement:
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
        '''
        elif 'Loop_Control_Statements' in statement:
            if 'While_Loop_curly_braces' in statement['Loop_Control_Statements']:
                process_while_loop_curly_braces_f(assembly_code,
                    statement['Loop_Control_Statements']['While_Loop_curly_braces'], variable_offsets)

            elif 'While_Loop_single_line' in statement['Loop_Control_Statements']:
                process_while_loop_single_line_f(assembly_code,
                    statement['Loop_Control_Statements']['While_Loop_single_line'], variable_offsets)

            elif 'For_Loop_curly_braces' in statement['Loop_Control_Statements']:
                process_for_loop_curly_braces_f(assembly_code,
                    statement['Loop_Control_Statements']['For_Loop_curly_braces'], variable_offsets)
        '''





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















