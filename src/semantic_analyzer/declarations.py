from logger.logger import print_status
from src.semantic_analyzer.arrays import ArrayAnalyzer


class DeclarationsAnalyzer:
    def __init__(self):
        """
        Initializes the declaration analyzer.
        """

        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.initialized_arrays = {}
        self.uninitialized_arrays = {}
        self.depth = 0

    def analyze(self, declarations, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Performs semantic analysis on the declarations to ensure variable declarations and uses are valid.
        :param declarations: Declaration node.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on declarations...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        self.get_defined_variables(declarations)

        print_status("Semantic analysis on declarations completed.", True)

        return [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays]

    def get_defined_variables(self, node):
        """
        Initialize a dictionary to track defined variables.
        :param node: Declaration node.
        """

        for declaration in node:
            if 'variable_declaration_without_initialization' in declaration and declaration['variable_declaration_without_initialization'] is not None:

                variable = declaration['variable_declaration_without_initialization']
                var_name = variable['name']  # Get the variable name from the declaration.
                var_type = variable['type']  # Get the variable type from the declaration.
                self.push_back_uninitialized_variable(var_name, self.depth, var_type)
                continue
            elif 'variable_declaration_with_single_value_initialization' in declaration and declaration['variable_declaration_with_single_value_initialization'] is not None:

                variable = declaration['variable_declaration_with_single_value_initialization']
                self.check_decl_types(variable)  # Check if variable declaration has correct type.
                var_name = variable['name']  # Get the variable name from the declaration.
                var_type = variable['type']  # Get the variable type from the declaration.
                self.push_back_initialized_variable(var_name, self.depth, var_type)
                continue
            elif 'variable_declaration_with_arithmetic_operations' in declaration and declaration['variable_declaration_with_arithmetic_operations'] is not None:

                expression = declaration['variable_declaration_with_arithmetic_operations']
                var_name = expression['name']  # Get the variable name from the declaration.
                var_type = expression['type']  # Get the variable type from the declaration.
                self.push_back_initialized_variable(var_name, self.depth, var_type)
                self.check_arithmetic_assign_types(expression)  # Check if variable declaration operation has correct type.
                continue
            elif 'array_declaration_without_initialization' in declaration and declaration['array_declaration_without_initialization'] is not None:

                array_analyzer = ArrayAnalyzer()
                [self.initialized_arrays, self.uninitialized_arrays] = array_analyzer.analyze(declaration, self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that array declarations are correct.
                continue
            elif 'array_declaration_with_initialization' in declaration and declaration['array_declaration_with_initialization'] is not None:

                array_analyzer = ArrayAnalyzer()
                [self.initialized_arrays, self.uninitialized_arrays] = array_analyzer.analyze(declaration, self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays, self.depth)  # Make sure that array declarations are correct.
                continue

    def push_back_initialized_variable(self, var_name, dep, var_type):
        """
        Push back initialised variable into variable list.
        :param var_name: Variable name.
        :param dep: Depth of the variable.
        :param var_type: Variable type.
        """

        if (var_name, dep) in self.initialized_variables:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Variable redefinition", Exception(f"Variable '{var_name}' in depth '{dep}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.initialized_variables[(var_name, dep)] = var_type

    def push_back_uninitialized_variable(self, var_name, dep, var_type):
        """
        Push back initialised variable into variable list.
        :param var_name: Variable name.
        :param dep: Depth of the variable.
        :param var_type: Variable type.
        """

        if (var_name, dep) in self.uninitialized_variables:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Variable redefinition", Exception(f"Variable '{var_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.uninitialized_variables[(var_name, dep)] = var_type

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

    def check_decl_types(self, variable):
        """
        Checks types in the AST node.
        :param variable: The variable to check.
        """

        var_name = variable['name']  # Get the variable name from the declaration.
        var_type = variable['type']  # Get the variable type from the declaration.
        var_value_key = variable['value']  # Get the variable type from the declaration.
        [var_value, var_value_type] = self.get_value_and_type(var_value_key)  # Get the value and its type to be checked.

        if var_value_type != var_type:
            print_status("Decl type", Exception(f"'{var_name}' has wrong type of declaration value: '{var_value}' is not '{var_type}' "))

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
            if isinstance(value, int):
                if value > 2147483647 or value < -2147483648:
                    print_status("Int size", Exception(
                        f"Invalid integer size: '{value}' "))  # throw error if int is too big or too small do not match
            elif isinstance(value, str):
                if int(value) > 2147483647 or int(value) < -2147483648:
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

        var_name = node['name']  # Get the variable name from the declaration.
        var_type = self.get_variable_type(var_name, 0)
        expression = node['expression']

        values = self.extract_values(expression)  # Get the arithmetic values and variables.

        for value in values:
            if 'variable' in value and value['variable'] is not None:  # Check the variables
                self.check_arithmetic_variable_assignment_types(var_name, value)  # Check if variable assignment has correct type.
            else:  # Check the values
                self.check_arithmetic_value_assignment_types(var_name, value)  # Check if value assignment has correct type.

    def extract_values(self, node):
        """
        Get all the values from an arithmetic declaration
        :param node: The AST node to check.
        """
        values = []

        def recursive_extract(d):
            if isinstance(d, dict):
                for key, value in d.items():
                    if key == 'value':
                        values.append(value)
                    recursive_extract(value)
            elif isinstance(d, list):
                for item in d:
                    recursive_extract(item)

        recursive_extract(node)
        return values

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
