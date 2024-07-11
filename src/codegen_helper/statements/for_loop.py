def process_for_loop_curly_braces(self, for_ast):
    """
    for_initialisation:
        initialisation

    for_start_id:
        condition
            true:   springe zur for_body_id
            false:  springe zur for_end_id
    for_body_id:
        statements
        i++
    jmp for_start_id
    for_end_label:
    :param param:
    :return:
    """

    self.assembly_code.append('\n# For-Loop Statement\n')
    self.assembly_code.append(f'for_initialisation_{self.loop_statement_counter}:')

    if 'variable_declaration_with_single_value_initialization' in for_ast:
        self.process_single_value_declaration \
            (for_ast['variable_declaration_with_single_value_initialization'])
    elif 'single_value_assignment' in for_ast:
        self.process_single_value_assignment(for_ast['single_value_assignment'])

    current_if_id = self.loop_statement_counter
    self.loop_statement_counter += 1  # Zähler hier erhöhen

    for_start_label = f"for_start_{current_if_id}"
    for_body_label = f"for_body_{current_if_id}"
    for_end_label = f"for_end_{current_if_id}"

    self.loop_end_labels.append(for_end_label)

    self.assembly_code.append(f'\n{for_start_label}:\n')
    self.process_statement_condition(for_ast['condition'], for_body_label, for_end_label, current_if_id)

    self.assembly_code.append(f'\n{for_body_label}:\n')

    # Inhalt des Blocks verarbeiten
    for content in for_ast.get('body', []):
        self.process_statements([content])

    iteration = for_ast.get('iteration')
    self.handel_iteration(iteration)

    self.assembly_code.append(f'\tjmp {for_start_label}\n')
    self.assembly_code.append(f'\n{for_end_label}:\n')


def handel_iteration(self, iteration_ast):
    """
    "iteration": {
        "name": "index_bubble",
        "increment": "++"
    },
    """
    self.assembly_code.append(f'\n\t# "iteration": {iteration_ast}\n')
    print(iteration_ast)
    variable_name = iteration_ast["name"]

    self.assembly_code.append(f'\tmov r11, [{variable_name}]\n')
    self.assembly_code.append(f'\tmov r12, 1\n')
    if 'increment' in iteration_ast:
        self.assembly_code.append(f'\tadd r11, r12\n')
    elif 'decrement' in iteration_ast:
        self.assembly_code.append(f'\tsub r11, r12\n')
    self.assembly_code.append(f'\tmov [{variable_name}], r11\n')







