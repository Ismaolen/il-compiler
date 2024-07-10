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
                elif 'array_single_value_assignment' in assignment:
                    self.array_single_value_assignment(
                        assignment['array_single_value_assignment'])
