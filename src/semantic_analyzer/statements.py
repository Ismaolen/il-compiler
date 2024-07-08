from logger.logger import print_status
from src.semantic_analyzer.declarations import DeclarationsAnalyzer
from src.semantic_analyzer.assignments import AssignmentsAnalyzer
from src.semantic_analyzer.arrays import ArrayAnalyzer
from src.semantic_analyzer.prints import PrintAnalyzer


class StatementsAnalyzer:
    def __init__(self):
        """
        Initializes the statement analyzer.
        """
        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.initialized_arrays = {}
        self.uninitialized_arrays = {}
        self.depth = 0

    def analyze(self, statements, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Performs semantic analysis on the statements to ensure variable declarations and uses are valid.
        :param statements: Statements node.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on statements...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth + 1

        for control_statement in statements:
            if 'Decision_Making_Control_Statements' in control_statement and control_statement['Decision_Making_Control_Statements'] is not None:
                decision_statement = control_statement['Decision_Making_Control_Statements']

                if 'Simple_if_statement' in decision_statement and decision_statement['Simple_if_statement'] is not None:
                    simple_if_statement = decision_statement['Simple_if_statement']

                    if 'if_body_curly_braces' in simple_if_statement and simple_if_statement['if_body_curly_braces'] is not None:
                        self.check_condition(simple_if_statement['if_body_curly_braces']['condition'], 0)  # Check the types of the if statement.
                        self.check_statement_body(simple_if_statement['if_body_curly_braces']['body'])  # Check the body of the if statement.
                        self.delete_scoped_data()
                    continue

                elif 'If_else_statement' in decision_statement and decision_statement['If_else_statement'] is not None:
                    if_else_statement = decision_statement['If_else_statement']

                    if 'if_body_curly_braces' in if_else_statement and if_else_statement['if_body_curly_braces'] is not None:
                        self.check_condition(if_else_statement['if_body_curly_braces']['condition'],0)  # Check the types of the if statement.
                        self.check_statement_body(if_else_statement['if_body_curly_braces']['body'])  # Check the body of the if statement.
                        self.delete_scoped_data()
                    if 'else_body_curly_braces' in if_else_statement and if_else_statement['else_body_curly_braces'] is not None:
                        self.check_statement_body(if_else_statement['else_body_curly_braces']['body'])  # Check the body of the if statement.
                        self.delete_scoped_data()
                    continue

            elif 'Loop_Control_Statements' in control_statement and control_statement['Loop_Control_Statements'] is not None:
                loop_statement = control_statement['Loop_Control_Statements']

                if 'While_Loop_curly_braces' in loop_statement and loop_statement['While_Loop_curly_braces'] is not None:
                    while_loop = loop_statement['While_Loop_curly_braces']

                    self.check_condition(while_loop['condition'], 1)  # Check the types of the while loop.
                    self.check_statement_body(while_loop['body'])  # Check the body of the while loop.
                    self.delete_scoped_data()
                    continue

        print_status("Semantic analysis on statements completed.", True)

        return [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays]

    def delete_scoped_data(self):
        """
        Gets rid of the scoped data, when leaving the scope
        """

        self.initialized_variables = {key: value for key, value in self.initialized_variables.items() if key[1] <= self.depth - 1}  # Remove scoped initialized variables
        self.uninitialized_variables = {key: value for key, value in self.uninitialized_variables.items() if key[1] <= self.depth - 1}  # Remove scoped uninitialized variables
        array_analyzer = ArrayAnalyzer()
        [self.initialized_arrays, self.uninitialized_arrays] = array_analyzer.remove_unscoped_arrays(self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Remove scoped arrays

    def check_statement_body(self, body):
        """
        Performs semantic analysis on the body to ensure variable declarations and uses are valid.
        :param body: Statement body node.
        """

        for block in body:
            if 'Declarations' in block and block['Declarations'] is not None:
                declarations_analyzer = DeclarationsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays] = declarations_analyzer.analyze(block['Declarations'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Initialize a dictionary to track defined variables.
                # Combine scope variables and global variables, so that both can be used in further assignments and statements
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                assignments_analyzer = AssignmentsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays] = assignments_analyzer.analyze(block['Assignments'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that assignments are correct.
                continue
            elif 'Statements' in block and block['Statements'] is not None:
                statements_analyzer = StatementsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays] = statements_analyzer.analyze(block['Statements'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that assignments are correct.
                continue
            elif 'PrintStatements' in block and block['PrintStatements'] is not None:
                print_analyzer = PrintAnalyzer()
                print_analyzer.analyze(block['PrintStatements'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that print statements are correct.
                continue

    def check_condition(self, condition, statement_type):
        """
        Checks types in the AST node. We don't need to check || and && conditions.
        :param condition: The condition to check.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        single_condition = condition['left'][0]

        while 'left' in single_condition and single_condition['left'] is not None:
            single_condition = single_condition['left'][0]

            if 'condition' in single_condition and single_condition['condition'] is not None:  # Condition has an || or && operation
                condition_list = []
                condition_list.extend(self.find_conditions_recursive(condition))  # Find all ==, !=, <, ... conditions

                for condition in condition_list:
                    left_condition = condition['left'][0]['left'][0]['left'][0]
                    left = self.get_condition_value(left_condition)

                    right_condition = condition['left'][0]['left'][0]['left'][1]
                    right = self.get_condition_value(right_condition)

                    self.check_condition_types(left, right, statement_type)
                break

            elif 'operator' in single_condition and single_condition['operator'] is not None:  # Condition has no || or && operation
                left_condition = single_condition['left'][0]
                left = self.get_condition_value(left_condition)  # Get left condition

                right_condition = single_condition['left'][1]
                right = self.get_condition_value(right_condition)  # Get right condition

                self.check_condition_types(left, right, statement_type)  # Check the types of left and right
                break

            elif 'value' in single_condition and single_condition['value'] is not None:  # If no condition, but single value (if(true))
                single_var = single_condition['value']

                self.check_condition_types(single_var, None, statement_type)  # Check the type of the single value
                break

    def find_conditions_recursive(self, data):
        """
        Search data for a condition and return it.
        :param data: Possible conditions.
        :return conditions: The found conditions.
        """

        conditions = []

        if isinstance(data, list):
            for item in data:
                conditions.extend(self.find_conditions_recursive(item))
        elif isinstance(data, dict):
            if "condition" in data:
                conditions.append(data["condition"])
            if "left" in data:
                conditions.extend(self.find_conditions_recursive(data["left"]))

        return conditions

    def get_condition_value(self, condition):
        """
        Get a value and its type from a key.
        :param condition: Value condition to get the value and type of.
        :return value: The value with its type.
        """

        while 'left' in condition and condition['left'] is not None:
            condition = condition['left'][0]

            if 'value' in condition and condition['value'] is not None:
                value = condition['value']

                return value

    def check_condition_types(self, left, right, statement_type):
        """
        Get a value and its type from a key.
        :param left: Left value and type.
        :param right: Right value and type.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        var1, var2, var1_type, var2_type = 'None'

        if 'variable' in left and left['variable'] is not None:
            var1 = left['variable']  # Get the first variable.
            var1_type = self.get_variable_type(var1)  # Get the first variable type.
        else:
            [var1, var1_type] = self.get_value_and_type(left)  # Get the first value and type.

        if right is not None:
            if 'variable' in right and right['variable'] is not None:
                var2 = right['variable']  # Get the first variable.
                var2_type = self.get_variable_type(var2)  # Get the first variable type.
            else:
                [var2, var2_type] = self.get_value_and_type(right)  # Get the first value and type.

        if right is None:
            if var1_type != 'boolean':  # If single value is no boolean
                if statement_type == 0:
                    print_status("If type", Exception(
                        f"If-Statement: '{var1}' doesn't have booelan-type: Type is '{var1_type}' "))
                elif statement_type == 1:
                    print_status("If type", Exception(
                        f"While-Loop: '{var1}' doesn't have booelan-type: Type is '{var1_type}' "))
            return

        if var1_type != var2_type:
            if statement_type == 0:
                print_status("If type", Exception(
                    f"If-Statement: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))
            elif statement_type == 1:
                print_status("If type", Exception(
                    f"While-Loop: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))

    def get_variable_type(self, var_name):
        """
        Get a variable type of the variable lists.
        :param var_name: Variable name.
        :return var_type: Variable type.
        """

        var_type = 'none'  # Variable type to be returned.

        for dep in range(self.depth-1, -1, -1):
            if (var_name, dep) in self.uninitialized_variables:
                print_status("Undefined", Exception(
                    f"Cannot use '{var_name}' in a statement, '{var_name}' has not been initialised yet"))  # throw error if variable has not been defined yet
            elif (var_name, dep) in self.initialized_variables:
                var_type = self.initialized_variables[(var_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Variable '{var_name}' does not exist"))  # throw error if variable does not exist

    def get_value_and_type(self, value_key):
        """
        Get a value and its type from a key.
        :param value_key: Value key to get the value and type of.
        :return value: The actual value.
        :return value_type: Value type.
        """

        value = 'none'  # Value to be returned.
        value_type = 'none'  # Type to be returned.

        if 'int_value' in value_key and value_key['int_value'] is not None:
            value_type = 'integer'  # Get the type
            value = value_key['int_value']  # Get the value
        elif 'boolean_value' in value_key and value_key['boolean_value'] is not None:
            value_type = 'boolean'  # Get the type
            value = value_key['boolean_value']  # Get the value
        elif 'char_value' in value_key and value_key['char_value'] is not None:
            value_type = 'char'  # Get the type
            value = value_key['char_value']  # Get the value
        elif 'str_value' in value_key and value_key['str_value'] is not None:
            value_type = 'string'  # Get the type
            value = value_key['str_value']  # Get the value

        return [value, value_type]
