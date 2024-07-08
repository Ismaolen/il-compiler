from logger.logger import print_status


class ZeroDivisionAnalyzer:
    def __init__(self):
        """
        Initializes the zero division analyzer.
        """

    def analyze(self, ast):
        """
        Performs semantic analysis on the declarations to ensure variable declarations and uses are valid.
        :param ast: The ast to check.
        """

        print_status("Performing semantic analysis for zero divisions...", True)

        for block in ast['Model']:
            if 'Declarations' in block and block['Declarations'] is not None:
                self.check_declarations(block['Declarations'])
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                self.check_assignments(block['Assignments'])
                continue
            elif 'Statements' in block and block['Statements'] is not None:
                self.check_statements(block['Statements'])
                continue

        print_status("Semantic analysis for zero divisions completed.", True)

    def check_declarations(self, node):
        """
        Initialize a dictionary to track defined variables.
        :param node: The declarations to check.
        """

        for declaration in node:
            if 'variable_declaration_with_arithmetic_operations' in declaration and declaration['variable_declaration_with_arithmetic_operations'] is not None:
                expression = declaration['variable_declaration_with_arithmetic_operations']
                self.check_expression(expression['name'], expression['expression'])  # Check if variable declaration operation has correct type.
                continue
            else:
                continue

    def check_assignments(self, node):
        """
        Checks assignment types in the AST node.
        :param node: The assignments to check.
        """

        for assignment in node:
            if 'assignment_with_arithmetic_operations' in assignment and assignment is not None:
                expression = assignment['assignment_with_arithmetic_operations']
                self.check_expression(expression['variable'], expression['expression'])  # Make sure that arithmetic assignments are correct.
                continue
            else:
                continue

    def check_statements(self, node):
        """
        Checks statement types in the AST node.
        :param node: The statements to check.
        """

        for control_statement in node:
            if 'Decision_Making_Control_Statements' in control_statement and control_statement['Decision_Making_Control_Statements'] is not None:
                decision_statement = control_statement['Decision_Making_Control_Statements']
                if 'Simple_if_statement' in decision_statement and decision_statement['Simple_if_statement'] is not None:
                    simple_if_statement = decision_statement['Simple_if_statement']

                    if 'if_body_curly_braces' in simple_if_statement and simple_if_statement['if_body_curly_braces'] is not None:
                        self.check_statement_body(simple_if_statement['if_body_curly_braces']['body'])  # Check the body of the if statement.

                    continue

                elif 'If_else_statement' in decision_statement and decision_statement['If_else_statement'] is not None:
                    if_else_statement = decision_statement['If_else_statement']

                    if 'if_body_curly_braces' in if_else_statement and if_else_statement['if_body_curly_braces'] is not None:
                        self.check_statement_body(if_else_statement['if_body_curly_braces']['body'])  # Check the body of the if statement.

                    if 'else_body_curly_braces' in if_else_statement and if_else_statement['else_body_curly_braces'] is not None:
                        self.check_statement_body(if_else_statement['else_body_curly_braces']['body'])  # Check the body of the if statement.

                    continue

            elif 'While_Loop' in control_statement and control_statement['While_Loop'] is not None:
                while_loop = control_statement['While_Loop']
                self.check_statement_body(while_loop['body'])  # Check the body of the while loop.

                continue

    def check_statement_body(self, body):
        """
        Checks value assignment of a variable.
        :param body: The statement body.
        """

        for block in body:
            if 'Declarations' in block and block['Declarations'] is not None:
                self.check_declarations(block['Declarations'])
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                self.check_assignments(block['Assignments'])
                continue
            elif 'Statements' in block and block['Statements'] is not None:
                self.check_statements(block['Statements'])
                continue

    def check_expression(self, var_name, node):
        """
        Checks arithmetic assignment types in the AST node.
        :param var_name: The variable to check for zero division.
        :param node: The AST node to check.
        """

        if 'left' in node and node['left'] is not None:  # if it is not a left in the rights
            if 'rights' in node and node['rights'] is not None:  # if it is the base left with rights
                # left_val = node['left']['left']['value']  # Get the left value
                #operators = node['ops'][0]  # Get the operator
                operators = node['ops']  # Get the operator
                right_node = node['rights']  # Get the right node
            else:  # if it is the base left without rights
                # left_val = node['left']['left']['value']  # Get the left value
                #operators = node['left']['ops'][0]  # Get the operator
                operators = node['left']['ops']  # Get the operator
                right_node = node['left']['rights']  # Get the right node
        else:  # if it is a left in the rights
            # left_val = node[0]['left']['value']  # Get the left value
            right_node = node[0]['rights']  # Get the right node
            operators = node[0]['ops']  # Get the operator

        for right, operator in zip(right_node, operators):  # Check the rights
            if 'rights' in right and right is not None:  # If other right exist, we need to go deeper
                self.check_expression(var_name, right_node)
            elif 'left' in right and right is not None:  # If no right but left exist, we hit the bottom
                right_val = right['left']['value']
                if 'variable' in right_val and right_val['variable'] is not None:
                    # self.check_arithmetic_variable_assignment_types(right_val)  # Check if variable assignment has correct type.
                    pass
                else:
                    self.check_null_div(var_name, operator, right_val)  # Check if value assignment has correct type.
            else:  # If no other right is in the right node, we hit the bottom
                right_val = right['value']  # Get the right value

                if 'variable' in right_val and right_val['variable'] is not None:
                    # self.check_arithmetic_variable_assignment_types(right_val)  # Check if variable assignment has correct type.
                    pass
                else:
                    self.check_null_div(var_name, operator, right_val)  # Check if value assignment has correct type.

    def check_null_div(self, var_name, operator, var):
        """
        Checks value assignment of a variable.
        :param var_name: The variable to check for zero division.
        :param operator: The operator to check.
        :param var: The value to check if its zero.
        """

        if operator != '/':
            return

        val = self.get_value(var)

        if val == '0':
            print_status("Zero Division", Exception(
                f"'{var_name}' has an assignment error: Division by zero"))  # throw error if zero division occurred

    def get_value(self, value_key):
        """
        Get a value and its type from a key.
        :param value_key: Value key to get the value and type of.
        :return value: The actual value.
        :return value_type: Value type.
        """

        value = 'none'  # Value to be returned.

        if 'int_value' in value_key and value_key['int_value'] is not None:
            value = value_key['int_value']  # Get the value
        elif 'boolean_value' in value_key and value_key['boolean_value'] is not None:
            value = value_key['boolean_value']  # Get the value
        elif 'char_value' in value_key and value_key['char_value'] is not None:
            value = value_key['char_value']  # Get the value
        elif 'str_value' in value_key and value_key['str_value'] is not None:
            value = value_key['str_value']  # Get the value

        return value
