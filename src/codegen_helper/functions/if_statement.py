from src.codegen_helper.conditions.condition import comparison_code_revers
from src.codegen_helper.conditions.traverse_condition import traverse, LogicalOperation, RelationalOperation, Value, \
    ArithmeticOperation, UnaryOperation
from src.codegen_helper.functions.offset import Offset


def process_simple_if_statement_f(self, assembly_code: list, if_statement: dict, variable_offsets: dict, current_offset: Offset):
    assembly_code.append('\n# Simple If Statement')
    current_if_id = self.if_statement_counter
    self.if_statement_counter += 1  # Zähler hier erhöhen

    if_body = if_statement.get('if_body_single_line') or if_statement.get('if_body_curly_braces')
    self.process_simple_if_body_f(if_body, current_if_id, assembly_code, variable_offsets, current_offset)



def process_simple_if_body_f(self, body, if_id, assembly_code: list, variable_offsets: dict, current_offset: Offset):
    start_label = f'if_start_{if_id}'
    body_label = f'if_body_{if_id}'
    end_label = f'if_end_{if_id}'

    assembly_code.append(f'\n{start_label}:\n')
    self.process_statement_condition_f(assembly_code, variable_offsets, body['condition'], body_label, end_label, if_id)

    assembly_code.append(f'\n{body_label}:\n')
    # Inhalt des Blocks verarbeiten
    for content in body.get('body', []):
        self.process_statements_function_f([content], assembly_code, current_offset, variable_offsets)
    assembly_code.append(f'\n{end_label}:\n')

def process_statement_condition_f(self, assembly_code: list, variable_offsets: dict, condition, body_label, end_label, if_id):
    structured_data = traverse(condition)
    print(structured_data)
    assembly_output = self.process_conditions_f(variable_offsets, structured_data, label_true=body_label, label_false=end_label,
                                              if_id=if_id)
    formatted_assembly_condition = self.process_assembly_output(assembly_output, body_label, end_label)
    assembly_code += formatted_assembly_condition





def process_if_else_statement_f(self, assembly_code: list, if_else_statement: dict, variable_offsets: dict, current_offset: Offset):
    assembly_code.append('\n# If Else Statement')
    current_if_id = self.if_statement_counter
    self.if_statement_counter += 1  # Zähler hier erhöhen

    if_body = if_else_statement.get('if_body_single_line') or if_else_statement.get('if_body_curly_braces')
    self.process_if_else_body_f(if_body, assembly_code, variable_offsets, current_offset, current_if_id, is_if_body=True)

    else_body = if_else_statement.get('else_body_single_line') or if_else_statement.get('else_body_curly_braces')
    if else_body:
        self.process_if_else_body_f(else_body, assembly_code, variable_offsets, current_offset, current_if_id, is_else_body=True)


def process_if_else_body_f(self, body, assembly_code: list, variable_offsets: dict, current_offset: Offset,  if_id, is_if_body=False, is_else_body=False):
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

    assembly_code.append(f'\n{start_label}:\n')
    if is_if_body:
        self.process_statement_condition_f(assembly_code, variable_offsets, body['condition'], body_label, end_label, if_id)

    if is_if_body:
        assembly_code.append(f'\n{body_label}:\n')
    # Inhalt des Blocks verarbeiten
    for content in body.get('body', []):
        self.process_statements_function_f([content], assembly_code, current_offset, variable_offsets)

    if is_if_body:
        assembly_code.append(f'    jmp {end_else_label}\n')
    # elif is_else_body:
    #        assembly_code.append(f'    jmp {end_label}')  # Springe zum Ende, um das Else zu überspringen

    if is_else_body:
        assembly_code.append(f'\n{end_label}:\n')










def process_conditions_f(self, variable_offsets: dict,  expr, label_true="IF_BODY_0", label_false="IF_END_0", depth=0, if_id=0):
    commands = []
    indent = "    " * depth
    print(expr)

    if isinstance(expr, LogicalOperation):
        if expr.operator == '||':
            # commands.append(f"{indent} # {expr.operator}")
            next_label = f"OR_TRUE_{depth + 1}_{if_id}"
            # Nur für den rechten Teil der OR-Operation wird ein neues Label gesetzt

            commands += self.process_conditions_f(variable_offsets, expr.left, label_true, next_label, depth + 1)
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}, {next_label}")
            commands.append(f"{indent}{next_label}:")  # Setze neues Label für den rechten Ausdruck

            commands += self.process_conditions_f(variable_offsets, expr.right, label_true, label_false, depth + 1)
            # commands.append(f"{indent} # {expr.operator}")
        elif expr.operator == '&&':
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")
            # Keine neuen Labels zwischen AND-Verknüpfungen, da beide Bedingungen wahr sein müssen
            commands += self.process_conditions_f(variable_offsets, expr.left, label_true, label_false, depth + 1)
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")
            commands += self.process_conditions_f(variable_offsets, expr.right, label_true, label_false, depth + 1)
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")

    elif isinstance(expr, RelationalOperation):

        if isinstance(expr.left, Value) and isinstance(expr.right, Value):
            # commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            left_value_code = self.process_values_f(expr.left, indent, 'rax', variable_offsets)
            right_value_code = self.process_values_f(expr.right, indent, 'rbx', variable_offsets)
            # Füge die generierten Codes für linke und rechte Werte hinzu
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            commands.append(f"{indent} # left={expr.left}")
            commands.append(f"{indent} # left={expr.right}")
            commands.append([left_value_code,
                             right_value_code,
                             f"{indent} cmp rax, rbx",
                             f"{indent} {comparison_code_revers[expr.operator]}",
                             #f"{indent} {comparison_code_revers[expr.operator]} {label_false} {label_true}",
                             ])
            # commands.append(f"{indent} jmp {label_true}")
            # commands.append(f"{indent} jmp {label_false}")
        elif isinstance(expr.left, ArithmeticOperation) and isinstance(expr.right, Value):
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            commands.append(f"{indent} # left={expr.left}")
            commands.append(f"{indent} # right={expr.right}")

            print(expr)
            commands += self.process_conditions_f(variable_offsets, expr.left, label_true, label_false, depth + 1)

            commands.append(f"{indent} # right={expr.right}")
            right_value_code = self.process_values_f(expr.right, indent, 'rbx', variable_offsets)
            commands.append([right_value_code,
                             f"{indent} cmp rax, rbx",
                             f"{indent} {comparison_code_revers[expr.operator]}",
                             ])

        elif isinstance(expr.left, Value) and isinstance(expr.right, ArithmeticOperation):
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            commands.append(f"{indent} # left={expr.left}")
            commands.append(f"{indent} # right={expr.right}")
            # print(expr)
            left_value_code = self.process_values_f(expr.left, indent, 'rbx', variable_offsets)
            commands += self.process_conditions_f(variable_offsets, expr.right, label_true, label_false, depth + 1)
            commands.append([left_value_code,
                             f"{indent} cmp rbx, rax",
                             f"{indent} {comparison_code_revers[expr.operator]}",
                             ])

            # commands += self.process_conditions_f(expr.right, label_true, label_false, depth + 1)

    elif isinstance(expr, ArithmeticOperation):
        self.evaluate_arithmetic_expr_f(variable_offsets, expr, commands, indent, depth)

    elif isinstance(expr, UnaryOperation):
        if expr.operator == '!':
            print(expr.operand)
            value_code = self.process_values_f(expr.operand, indent, 'rax', variable_offsets)

            commands.append(f"\n{indent} # UnaryOperation(operator='{expr.operator}', operand={expr.operand})")
            commands.append([value_code,
                             # [f"{indent} movzx rax, byte ptr [{expr.operand.variable}]",
                             f"{indent} test rax, rax",
                             # f"{indent} jz {label_false}"
                             f"{indent} jnz "
                             ])
            # commands.append(f"{indent}# Springt, wenn boolean-value True ist")
            # exit(0)
    elif isinstance(expr, Value):
        # commands.append(process_values_f(expr, indent, 'rax'))
        value_code = self.process_values_f(expr, indent, 'rax', variable_offsets)
        commands.append(f"\n{indent} # Value(variable='{expr}')")
        commands.append([value_code,
                         # [f"{indent} movzx rax, byte ptr [{expr.variable}]",
                         f"{indent} test rax, rax ",
                         f"{indent} jz "
                         ])
        # commands.append(f"{indent}# Springt zur {label_false} wenn boolean_value falsch ist")
        # commands.append(f"{indent} jmp {label_false}\t# sonst Springe zu nächsten Or_label")
    return commands

