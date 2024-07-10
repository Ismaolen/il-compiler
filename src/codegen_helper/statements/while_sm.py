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
