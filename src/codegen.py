from logger.logger import print_status
from src.codegen_helper.conditions.process_value import *
from src.data_storage import load_data_from_json
from src.codegen_helper.conditions.condition import *
from src.codegen_helper.declarations.array_helper import *
from src.codegen_helper.declarations.arithmetic_operations import *
# https://www.tutorialspoint.com/assembly_programmin
# https://www.tutorialspoint.com/assembly_programming/assembly_strings.htm
from src.codegen_helper.statements.process_statements import *
from src.codegen_helper.statements.print_functions_epilog import *
from src.codegen_helper.statements.prints import *
from src.codegen_helper.declarations.declarations import *
from src.codegen_helper.declarations.assignment import *
from src.codegen_helper.statements.if_else import *
from src.codegen_helper.statements.while_loop import *
from src.codegen_helper.statements.for_loop import *
from src.codegen_helper.statements.func_calls import *
from src.codegen_helper.functions.procsess_function import *
from src.codegen_helper.functions.if_statement import *
from src.codegen_helper.functions.evalute_condition_expr import *
from src.codegen_helper.functions.process_value import *
from src.codegen_helper.functions.while_statement import *
from src.codegen_helper.functions.assign import process_single_value_assignment_f
from src.codegen_helper.functions.assign import process_arithmetic_assignment_f
from src.codegen_helper.functions.assign import process_assignment_with_function_call_f

class CodeGenerator:


    def __init__(self):


        self.ast = None
        self.assembly_code = []
        self.extern_functions = []
        self.functions = []


        self.asciz_variables = []
        self.quad_variables = []
        self.byte_variables = []
        self.space_variables = []
        self.variables = []


        self.print_function_counter = 0
        self.if_statement_counter = 0
        self.loop_statement_counter = 0
        self.loop_end_labels = []


        # self.if_statement_counter_f = 0
        #self.loop_statement_counter_f = 0
        #self.loop_end_labels_f = []


    # def handel_function_calls(self, function_name):
    # Fügt Funktionen zum aktuellen Kontext hinzu
    # self.function_calls[self.current_context].append(function_name)


    def generate_code(self):
        self.assembly_code.append('\n.intel_syntax noprefix\n')
        self.assembly_code.append('.section .text\n')

        self.add_print_functions('integer', 'buffer')
        self.add_print_functions('boolean', 'buffer')
        self.add_print_functions('string', 'str_buffer')

        self.assembly_code.append('\n.globl _start\n')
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
        self.add_extern_functions()
        self.add_functions()
        return ''.join(self.assembly_code)

    def add_extern_functions(self):
        self.extern_functions.append('.extern printf\n')
        self.extern_functions.append('.extern exit\n')
        for index, function in enumerate(self.extern_functions):
            self.assembly_code.insert(0 + index, function)

    def add_functions(self):
        start_index = self.assembly_code.index("\n.globl _start\n")
        for index, function in enumerate(self.functions):
            self.assembly_code.insert(start_index + index, function)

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



    process_values = process_values
    process_conditions = process_conditions
    process_assembly_output = process_assembly_output
    evaluate_primary_condition = evaluate_primary_condition
    evaluate_arithmetic_expr = evaluate_arithmetic_expr
    get_array_type = get_array_type
    get_variable_type = get_variable_type
    find_variable_index = find_variable_index

    process_array_assignment_with_arithmetic_operations = process_array_assignment_with_arithmetic_operations
    evaluate_expression = evaluate_expression
    evaluate_mul_expr = evaluate_mul_expr
    evaluate_primary = evaluate_primary
    process_statements = process_statements
    process_arithmetic_assignment = process_arithmetic_assignment
    process_single_value_assignment = process_single_value_assignment
    add_print_functions = add_print_functions
    add_pushs = add_pushs
    add_pops = add_pops
    exit_program = exit_program
    process_print_statement = process_print_statement
    declare_variables = declare_variables
    process_single_value_declaration = process_single_value_declaration
    process_variable_declaration_without_initialization = process_variable_declaration_without_initialization
    process_variable_declaration_with_arithmetic_operations = process_variable_declaration_with_arithmetic_operations
    process_array_declaration = process_array_declaration
    process_array_declaration_without_initialization = process_array_declaration_without_initialization

    process_while_loop_curly_braces = process_while_loop_curly_braces
    process_while_loop_single_line = process_while_loop_single_line
    process_simple_if_statement = process_simple_if_statement
    process_if_else_statement = process_if_else_statement
    process_simple_if_body = process_simple_if_body
    process_if_else_body = process_if_else_body
    process_jump_break_statement = process_jump_break_statement
    process_statement_condition = process_statement_condition
    array_single_value_assignment = array_single_value_assignment
    single_value_assignment = single_value_assignment
    process_for_loop_curly_braces = process_for_loop_curly_braces
    handel_iteration = handel_iteration
    handel_declaration_extern_functions = handel_declaration_extern_functions
    variable_declaration_with_function_call = variable_declaration_with_function_call
    process_function_calls = process_function_calls
    process_function = process_function
    process_print_f = process_print_f

    process_simple_if_statement_f = process_simple_if_statement_f
    process_if_else_statement_f = process_if_else_statement_f
    process_statement_f = process_statement_f
    process_simple_if_body_f = process_simple_if_body_f
    process_statements_function_f = process_statements_function_f

    process_statement_condition_f = process_statement_condition_f
    process_conditions_f = process_conditions_f

    evaluate_arithmetic_expr_f = evaluate_arithmetic_expr_f
    evaluate_primary_condition_f = evaluate_primary_condition_f
    process_values_f = process_values_f
    process_if_else_body_f = process_if_else_body_f
    process_while_loop_curly_braces_f = process_while_loop_curly_braces_f
    process_single_value_assignment_f = process_single_value_assignment_f
    assignment_f = assignment_f
    process_arithmetic_assignment_f = process_arithmetic_assignment_f
    process_assignment_with_function_call_f = process_assignment_with_function_call_f


