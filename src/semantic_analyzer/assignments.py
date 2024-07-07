from logger.logger import print_status
from src.semantic_analyzer.arrays import ArrayAnalyzer


class AssignmentsAnalyzer:
    def __init__(self):
        """
        Initializes the assignment analyzer.
        """

        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.initialized_arrays = {}
        self.uninitialized_arrays = {}
        self.depth = 0

    def analyze(self, assignments, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Performs semantic analysis on the assignments to ensure variable declarations and uses are valid.
        :param assignments: Declaration node.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on assignments...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        self.check_assign_types(assignments)

        print_status("Semantic analysis on assignments completed.", True)

        return [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays]

    def check_assign_types(self, node):
        """
        Checks assignment types in the AST node.
        :param node: The AST node to check.
        """

        for assignment in node:
            if 'single_value_assignment' in assignment and assignment is not None:
                self.check_single_assign_types(assignment['single_value_assignment'])  # Make sure that singular assignments are correct.
                continue
            elif 'assignment_with_arithmetic_operations' in assignment and assignment is not None:
                self.check_arithmetic_assign_types(assignment['assignment_with_arithmetic_operations'])  # Make sure that arithmetic assignments are correct.
                continue
            elif 'array_single_value_assignment' in assignment and assignment is not None:
                array_analyzer = ArrayAnalyzer()
                [self.initialized_arrays, self.uninitialized_arrays] = array_analyzer.check_array_assign(assignment['array_single_value_assignment'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that singular array assignments are correct.
                continue
            elif 'array_assignment_with_arithmetic_operations' in assignment and assignment is not None:
                array_analyzer = ArrayAnalyzer()
                [self.initialized_arrays, self.uninitialized_arrays] = array_analyzer.check_array_arithmetic_assign(assignment['array_assignment_with_arithmetic_operations'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that arithmetic assignments are correct.
                continue

        array_analyzer = ArrayAnalyzer()
        [self.initialized_arrays, self.uninitialized_arrays] = array_analyzer.remove_unscoped_arrays(self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Remove scoped arrays

    def push_back_initialized_variable(self, var_name, dep, var_type):
        """
        Push back initialised variable into variable list.
        :param var_name: Variable name.
        :param dep: Depth of the variable.
        :param var_type: Variable type.
        """

        if (var_name, dep) in self.initialized_variables:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Variable redefinition", Exception(f"Variable '{var_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.initialized_variables[(var_name, dep)] = var_type

    def pop_uninitialized_variable(self, var_name, var_type):
        """
        Pops an uninitialised variable and adds it to the initialised variable list.
        :param var_name: Variable name.
        :param var_type: Variable type.
        """

        for dep in range(self.depth, -1, -1):
            if (var_name, dep) in self.uninitialized_variables:
                self.push_back_initialized_variable(var_name, dep, var_type)  # Variable is not initialized, add to initialized variables.
                del self.uninitialized_variables[var_name, dep]  # And remove from uninitialized variables.

    def get_variable_type(self, var_name, check_defined):
        """
        Get a variable type of the variable lists.
        :param var_name: Variable name.
        :param check_defined: Check if variable has been defined yet.
        :return var_type: Variable type.
        """

        var_type = 'none'  # Variable type to be returned.

        for dep in range(self.depth, -1, -1):
            if (var_name, dep) in self.uninitialized_variables:
                var_type = self.uninitialized_variables[(var_name, dep)]
                if dep == 0 and check_defined:
                    print_status("Undefined", Exception(
                        f"Cannot assign '{var_name}' to a variable, '{var_name}' has not been initialised yet"))  # throw error if variable has not been defined yet
                return var_type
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

    def check_single_assign_types(self, node):
        """
        Checks single assignment types in the AST node.
        :param node: The AST node to check.
        """

        var_value_key = node['value']  # Get the variable type from the declaration.

        if 'variable' in var_value_key and var_value_key['variable'] is not None:
            self.check_variable_assignment_types(node)  # Check if variable assignment has correct type.
        else:
            self.check_value_assignment_types(node)  # Check if value assignment has correct type.

    def check_arithmetic_assign_types(self, node):
        """
        Checks arithmetic assignment types in the AST node.
        :param node: The AST node to check.
        """

        var_name = node['variable']  # Get the variable name from the declaration.
        var_type = self.get_variable_type(var_name, 0)

        self.check_arithmetic_types(var_name, node['expression'])  # Test the arithmetic expression.

    def check_arithmetic_types(self, var_name, node):
        """
        Checks arithmetic assignment types in the AST node.
        :param var_name: The variable to check type against.
        :param node: The AST node to check.
        """

        if 'left' in node and node['left'] is not None:  # if it is not a left in the rights
            if 'rights' in node and node['rights'] is not None:  # if it is the base left with rights
                left_val = node['left']['left']['value']  # Get the left value
                right_node = node['rights']  # Get the right node
            else:  # if it is the base left without rights
                left_val = node['left']['left']['value']  # Get the left value
                right_node = node['left']['rights']  # Get the right node
        else:  # if it is a left in the rights
            left_val = node[0]['left']['value']  # Get the left value
            right_node = node[0]['rights']  # Get the right node

        if 'variable' in left_val and left_val['variable'] is not None:  # Check the left
            self.check_arithmetic_variable_assignment_types(var_name, left_val)  # Check if variable assignment has correct type.
        else:
            self.check_arithmetic_value_assignment_types(var_name, left_val)  # Check if value assignment has correct type.
        for right in right_node:  # Check the rights
            if 'rights' in right and right is not None:  # If other right exist, we need to go deeper
                self.check_arithmetic_types(var_name, right_node)
            elif 'left' in right and right is not None:  # If no right but left exist, we hit the bottom
                right_val = right['left']['value']
                if 'variable' in right_val and right_val['variable'] is not None:
                    self.check_arithmetic_variable_assignment_types(var_name, right_val)  # Check if variable assignment has correct type.
                else:
                    self.check_arithmetic_value_assignment_types(var_name, right_val)  # Check if value assignment has correct type.
            else:  # If no other right is in the right node, we hit the bottom
                right_val = right['value']  # Get the right value

                if 'variable' in right_val and right_val['variable'] is not None:
                    self.check_arithmetic_variable_assignment_types(var_name, right_val)  # Check if variable assignment has correct type.
                else:
                    self.check_arithmetic_value_assignment_types(var_name, right_val)  # Check if value assignment has correct type.

    def check_arithmetic_value_assignment_types(self, var_name, assign_val):
        """
        Checks value assignment of a variable.
        :param var_name: The variable to check type against.
        :param assign_val: The value to check its type.
        """

        var_type = self.get_variable_type(var_name, 0)

        [new_value, new_value_type] = self.get_value_and_type(
            assign_val)  # Get the new value and its type to be checked.

        if new_value_type != var_type:
            print_status("Assign type", Exception(
                f"'{var_name}' has wrong type of assignment: '{new_value}' is not '{var_type}' "))  # throw error if types do not match

    def check_arithmetic_variable_assignment_types(self, var_name, assign_var):
        """
        Checks variable assignment of a variable.
        :param var_name: The variable to check type against.
        :param assign_var: The variable to check its type.
        """

        var_type = self.get_variable_type(var_name, 0)

        new_var_name = assign_var['variable']  # Get the variable name of the assigned variable.
        new_var_type = self.get_variable_type(new_var_name, 1)

        if new_var_type != var_type:
            print_status("Assign var type", Exception(
                f"'{var_name}' has wrong type of assignment : '{new_var_name}' is not '{var_type}', it is '{new_var_type}' "))  # throw error if types do not match

    def check_value_assignment_types(self, variable):
        """
        Checks value assignment in the AST node.
        :param variable: The variable to check.
        """

        var_name = variable['variable']  # Get the variable name from the declaration.
        var_type = self.get_variable_type(var_name, 0)

        new_value_key = variable['value']  # Get the variable type from the declaration.
        [new_value, new_value_type] = self.get_value_and_type(
            new_value_key)  # Get the new value and its type to be checked.

        if new_value_type != var_type:
            print_status("Assign type", Exception(
                f"'{var_name}' has wrong type of assignment: '{new_value}' is not '{var_type}' "))  # throw error if types do not match

        self.pop_uninitialized_variable(var_name, var_type)

    def check_variable_assignment_types(self, variable):
        """
        Checks variable assignment in the AST node.
        :param variable: The variable to check.
        """

        var_name = variable['variable']  # Get the variable name from the declaration.
        var_type = self.get_variable_type(var_name, 0)

        new_var_key = variable['value']  # Get the variable type from the declaration.
        new_var_name = new_var_key['variable']  # Get the variable name of the assigned variable.
        new_var_type = var_type = self.get_variable_type(new_var_name, 1)

        if new_var_type != var_type:
            print_status("Assign var type", Exception(
                f"'{var_name}' has wrong type of assignment : '{new_var_name}' is not '{var_type}', it is '{new_var_type}' "))  # throw error if types do not match

        self.pop_uninitialized_variable(var_name, var_type)
