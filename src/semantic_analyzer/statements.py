from logger.logger import print_status
from src.semantic_analyzer.declarations import DeclarationsAnalyzer
from src.semantic_analyzer.assignments import AssignmentsAnalyzer
from src.semantic_analyzer.arrays import ArrayAnalyzer
from src.semantic_analyzer.prints import PrintAnalyzer
from src.codegen_helper.conditions.traverse_condition import *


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

    class Value:
        def __init__(self, variable=None, int_value=None, str_value=None, char_value=None, boolean_value=None, array=None, array_index=None):
            self.variable = variable
            self.int_value = int_value
            self.str_value = str_value
            self.char_value = char_value
            self.boolean_value = boolean_value
            self.array_name = array
            self.array_index = array_index

    class RelationalOperation:
        def __init__(self, left, operator, right):
            self.left = left
            self.operator = operator
            self.right = right

    class LogicalOperation:
        def __init__(self, left, operator, right):
            self.left = left
            self.operator = operator
            self.right = right

#TODO arithmetic condition check
    def extract_operations(self, node):
        """
        Extracts the operations of a condition.
        :param node: The condition to check.
        """
        relational_operations = []
        logical_operation_pairs = []
        single_values = []

        def extract_value(value):
            """
            Extracts the values in a condition.
            :param node: The node to extract the values from.
            """
            if value.variable is not None:
                return 'variable', value.variable
            elif value.int_value is not None:
                return 'int_value', value.int_value
            elif value.str_value is not None:
                return 'str_value', value.str_value
            elif value.char_value is not None:
                return 'char_value', value.char_value
            elif value.boolean_value is not None:
                return 'boolean_value', value.boolean_value
            elif value.array_name is not None and value.array_index is not None:
                return 'array', (value.array_name, value.array_index)
            else:
                return None

        def recursive_extract(node):
            """
            Extracts the values in a condition.
            :param node: The node to extract the values from.
            """
            if isinstance(node, RelationalOperation):
                left_value = extract_value(node.left)
                right_value = extract_value(node.right)
                relational_operations.append((left_value, right_value))
            elif isinstance(node, LogicalOperation):
                left_value = None
                right_value = None

                if not isinstance(node.left, (RelationalOperation, LogicalOperation)):
                    left_value = extract_value(node.left)
                else:
                    recursive_extract(node.left)

                if not isinstance(node.right, (RelationalOperation, LogicalOperation)):
                    right_value = extract_value(node.right)
                else:
                    recursive_extract(node.right)

                if left_value and right_value:
                    logical_operation_pairs.append((left_value, right_value))
            elif isinstance(node, Value):
                value = extract_value(node)
                if value is not None:
                    single_values.append(value)

        recursive_extract(node)
        return relational_operations, logical_operation_pairs, single_values

    def check_condition(self, condition, statement_type):
        """
        Checks types in the AST node. We don't need to check || and && conditions.
        :param condition: The condition to check.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        structured_data = traverse(condition)
        #print(structured_data)

        # Extract operations from all structures
        relational_operations, logical_operations, single_values = self.extract_operations(structured_data)

        #print("Relational Operations:", relational_operations)
        #print("Logical Operation Values:", logical_operations)
        #print("Single Values:", single_values)

        for value in single_values:
            self.check_logical_type(value, statement_type)  # Check wether type of the value is boolean

        for operation in relational_operations:
            left = operation[0]
            right = operation[1]

            self.check_relational_types(left, right, statement_type)  # Check the type of the two values

        for operation in logical_operations:
            left = operation[0]
            right = operation[1]

            self.check_logical_types(left, right, statement_type)  # Check wether type of the two values is boolean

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

    def check_relational_types(self, left, right, statement_type):
        """
        Check the types of a relational expression.
        :param left: Left value and type.
        :param right: Right value and type.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        var1, var2, var1_type, var2_type = 'None'

        if 'variable' in left and left[1] is not None:
            var1 = left[1]  # Get the first variable.
            var1_type = self.get_variable_type(var1)  # Get the first variable type.
        elif 'array' in left and left[1] is not None:
            array_name = left[1][0]  # Get the first array.
            array_index = left[1][1]  # Get the first array index.
            var1 = self.get_array(array_name)  # Get the first array type.
            self.check_index(array_name, array_index)
            var1_type = var1[0]
        else:
            [var1, var1_type] = self.get_value_and_type_condition(left)  # Get the first value and type.

        if 'variable' in right and right[1]is not None:
            var2 = right[1]  # Get the first variable.
            var2_type = self.get_variable_type(var2)  # Get the first variable type.
        elif 'array' in right and right[1] is not None:
            array_name = right[1][0]  # Get the first array.
            array_index = right[1][1]  # Get the first array index.
            var1 = self.get_array(array_name)  # Get the first array type.
            self.check_index(array_name, array_index)
            var1_type = var1[0]
        else:
            [var2, var2_type] = self.get_value_and_type_condition(right)  # Get the first value and type.

        if var1_type != var2_type:
            if statement_type == 0:
                print_status("If type", Exception(
                    f"If-Statement relational operation: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))
            elif statement_type == 1:
                print_status("If type", Exception(
                    f"While-Loop relational operation: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))

    def check_logical_type(self, value, statement_type):
        """
        Check the type of a value.
        :param value: Value and type.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        var1 = 'None'
        var1_type = 'None'

        if 'variable' in value and value[0] is not None:
            var1 = value[1]  # Get the first variable.
            var1_type = self.get_variable_type(var1)  # Get the first variable type.
        elif 'array' in value and value[1] is not None:
            array_name = value[1][0]  # Get the first array.
            array_index = value[1][1]  # Get the first array index.
            var1 = self.get_array(array_name)  # Get the first array type.
            self.check_index(array_name, array_index)
            var1_type = var1[0]
        else:
            [var1, var1_type] = self.get_value_and_type_condition(value)  # Get the first value and type.

        if var1_type != 'boolean':  # If single value is no boolean
            if statement_type == 0:
                print_status("If type", Exception(
                    f"If-Statement logical operation: '{var1}' doesn't have booelan-type: Type is '{var1_type}' "))
            elif statement_type == 1:
                print_status("If type", Exception(
                    f"While-Loop logical operation: '{var1}' doesn't have booelan-type: Type is '{var1_type}' "))

    def check_logical_types(self, left, right, statement_type):
        """
        Check the types of a logical expression.
        :param left: Left value and type.
        :param right: Right value and type.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        var1, var2, var1_type, var2_type = 'None'

        if 'variable' in left and left[0] is not None:
            var1 = left[1]  # Get the first variable.
            var1_type = self.get_variable_type(var1)  # Get the first variable type.
        elif 'array' in left and left[1] is not None:
            array_name = left[1][0]  # Get the first array.
            array_index = left[1][1]  # Get the first array index.
            var1 = self.get_array(array_name)  # Get the first array type.
            self.check_index(array_name, array_index)
            var1_type = var1[0]
        else:
            [var1, var1_type] = self.get_value_and_type_condition(left)  # Get the first value and type.

        if 'variable' in right and right[0] is not None:
            var2 = right[1]  # Get the first variable.
            var2_type = self.get_variable_type(var2)  # Get the first variable type.
        elif 'array' in right and right[1] is not None:
            array_name = right[1][0]  # Get the first array.
            array_index = right[1][1]  # Get the first array index.
            var1 = self.get_array(array_name)  # Get the first array type.
            self.check_index(array_name, array_index)
            var1_type = var1[0]
        else:
            [var2, var2_type] = self.get_value_and_type_condition(right)  # Get the first value and type.

        if var1_type != 'boolean':  # If single value is no boolean
            if statement_type == 0:
                print_status("If type", Exception(
                    f"If-Statement logical operation: '{var1}' doesn't have booelan-type: Type is '{var1_type}' "))
            elif statement_type == 1:
                print_status("If type", Exception(
                    f"While-Loop logical operation: '{var1}' doesn't have booelan-type: Type is '{var1_type}' "))

        if var2_type != 'boolean':  # If single value is no boolean
            if statement_type == 0:
                print_status("If type", Exception(
                    f"If-Statement logical operation: '{var2}' doesn't have booelan-type: Type is '{var2_type}' "))
            elif statement_type == 1:
                print_status("If type", Exception(
                    f"While-Loop logical operation: '{var2}' doesn't have booelan-type: Type is '{var2_type}' "))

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

    def get_array(self, array_name):
        """
        Get an array from its name and depth.
        :param array_name: Name of the array.
        :param depth: Depth of the node.
        """

        var_type = 'none'  # Variable type to be returned.

        for dep in range(self.depth, -1, -1):
            if (array_name, dep) in self.uninitialized_arrays:
                var_type = self.uninitialized_arrays[(array_name, dep)]
                return var_type
            elif (array_name, dep) in self.initialized_arrays:
                var_type = self.initialized_arrays[(array_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Array '{array_name}' does not exist, thus cannot be used to assign a value to"))  # throw error if array does not exist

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
            if value > 2147483647 or value < -2147483648 :
                print_status("Int size", Exception(
                    f"Invalid integer size: '{value}' "))  # throw error if int is too big or too small do not match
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

    def get_value_and_type_condition(self, value_key):
        """
        Get a value and its type from a key.
        :param value_key: Value key to get the value and type of.
        :return value: The actual value.
        :return value_type: Value type.
        """

        value = 'none'  # Value to be returned.
        value_type = 'none'  # Type to be returned.

        if 'int_value' == value_key[0]:
            value_type = 'integer'  # Get the type
            value = value_key[1]  # Get the value
            if isinstance(value, int):
                if value > 2147483647 or value < -2147483648 :
                    print_status("Int size", Exception(
                        f"Invalid integer size: '{value}' "))  # throw error if int is too big or too small do not match
            elif isinstance(value, str):
                if int(value) > 2147483647 or int(value) < -2147483648:
                    print_status("Int size", Exception(
                        f"Invalid integer size: '{value}' "))  # throw error if int is too big or too small do not match
        elif 'boolean_value' == value_key[0]:
            value_type = 'boolean'  # Get the type
            value = value_key[1]  # Get the value
        elif 'char_value' == value_key[0]:
            value_type = 'char'  # Get the type
            value = value_key[1]  # Get the value
        elif 'str_value' == value_key[0]:
            value_type = 'string'  # Get the type
            value = value_key[1]  # Get the value

        return [value, value_type]

    def check_index(self, array_name, array_index):
        """
        Check the array index.
        :param array_name: Array name.
        :param array_size: Array size.
        """

        if isinstance(array_index, int):
            size = array_index

            if int(size) < 0:
                print_status("Wrong array index", Exception(f"'{array_name}' has invalid index: '{size}' "))
        elif array_index.isdigit():
            if int(array_index) < 0:
                print_status("Wrong array index", Exception(f"'{array_name}' has invalid index: '{int(array_index)}' "))
        else:
            variable = array_index
            variable_type = self.get_variable_type(variable)

            if variable_type != 'integer':
                print_status("Size type", Exception(f"'{array_name}' has wrong type of index: '{variable}' is type '{variable_type}' and not 'integer' "))