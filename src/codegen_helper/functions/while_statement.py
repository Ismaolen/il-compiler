from src.codegen_helper.functions.offset import Offset


def process_while_loop_curly_braces_f(self, assembly_code: list, while_ast, variable_offsets: dict, current_offset: Offset):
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
    assembly_code.append('\n# While-Loop Statement')
    current_if_id = self.loop_statement_counter
    self.loop_statement_counter += 1  # Zähler hier erhöhen

    while_start_label = f"while_start_{current_if_id}"
    while_body_label = f"while_body_{current_if_id}"
    while_end_label = f"while_end_{current_if_id}"

    self.loop_end_labels.append(while_end_label)

    assembly_code.append(f'\n{while_start_label}:\n')
    self.process_statement_condition_f(assembly_code, variable_offsets, while_ast['condition'], while_body_label, while_end_label, current_if_id)

    assembly_code.append(f'\n{while_body_label}:\n')

    # Inhalt des Blocks verarbeiten
    for content in while_ast.get('body', []):
        self.process_statements_function_f([content], assembly_code, current_offset, variable_offsets)
    assembly_code.append(f'\tjmp {while_start_label}\n')
    assembly_code.append(f'\n{while_end_label}:\n')
    pass