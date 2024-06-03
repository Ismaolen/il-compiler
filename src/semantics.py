from logger.logger import print_status
from src.data_storage import load_data_from_json, save_data_in_json_format


class SemanticAnalyzer:
    def __init__(self):
        """
        Initializes the semantic analyzer.
        """
        self.ast = None
        self.initialized_variables = {}
        self.uninitialized_variables = {}

    def load_ast(self, input_file):
        """
        Loads the AST from a file.
        :param input_file: Path to the file containing the AST.
        """
        self.ast = load_data_from_json(input_file)
        print_status(f"AST loaded from {input_file} for semantic analysis.", True)


    def analyze(self):
        """
        Performs semantic analysis on the AST to ensure variable declarations and uses are valid.
        """

        if self.ast is None:
            # Ensure there is an AST to analyze; raise an error if not
            print_status("Loading AST", Exception("No AST loaded. Please load an AST before performing analysis."))

        print_status("Performing semantic analysis...", True)

        for block in self.ast['Model']:
            if 'Declarations' in block and block['Declarations'] is not None:
                self.get_defined_variables(block['Declarations']) # Initialize a dictionary to track defined variables.
                continue

            if 'Assignments' in block and block['Assignments'] is not None:
                self.check_single_assign_types(block['Assignments'])  # Make sure that singular assignments are correct.
                continue

        print_status("Semantic analysis completed.", True)


    def get_defined_variables(self, node):
        """
        Initialize a dictionary to track defined variables.
        :param node: Declaration node.
        """

        for declaration in node:
            var_name = {}  # Get the variable name from the declaration.
            var_type = {}

            if ('variable_declaration_without_initialization' in declaration and
                    declaration['variable_declaration_without_initialization'] is not None):

                variable = declaration['variable_declaration_without_initialization']
                var_name = variable['name']  # Get the variable name from the declaration.
                var_type = variable['type']  # Get the variable type from the declaration.
                self.push_back_uninitialized_variable(var_name, var_type)
                continue

            if ('variable_declaration_with_single_value_initialization' in declaration and
                    declaration['variable_declaration_with_single_value_initialization'] is not None):

                variable = declaration['variable_declaration_with_single_value_initialization']
                self.check_decl_types(variable)  # Check if variable declaration has correct type.
                var_name = variable['name']  # Get the variable name from the declaration.
                var_type = variable['type']  # Get the variable type from the declaration.
                self.push_back_initialized_variable(var_name, var_type)
                continue


    def check_decl_types(self, variable):
        """
        Checks types in the AST node.
        :param variable: The variable to check.
        """
        var_name = variable['name']  # Get the variable name from the declaration.
        var_type = variable['type']  # Get the variable type from the declaration.
        var_value_key = variable['value']  # Get the variable type from the declaration.
        var_value_type = {} # The value type to be checked.
        var_value = {} # The value of the variable, used for errors.


        if ('int_value' in var_value_key and var_value_key['int_value'] is not None):
            var_value_type = 'integer'  # Get the variable type from the declaration.
            var_value = var_value_key['int_value']

        if ('boolean_value' in var_value_key and var_value_key['boolean_value'] is not None):
            var_value_type = 'boolean'  # Get the variable type from the declaration.
            var_value = var_value_key['boolean_value']

        if ('char_value' in var_value_key and var_value_key['char_value'] is not None):
            var_value_type = 'char'  # Get the variable type from the declaration.
            var_value = var_value_key['char_value']

        if ('str_value' in var_value_key and var_value_key['str_value'] is not None):
            var_value_type = 'string'  # Get the variable type from the declaration.
            var_value = var_value_key['str_value']

        if var_value_type != var_type:
            print_status("Decl type", Exception(f"'{var_name}' has wrong type of declaration value: '{var_value}' is not '{var_type}' "))


    def push_back_initialized_variable(self, var_name, var_type):
        """
        Push back initialised variable into variable list.
        :param var_name: Variable name.
        :param var_type: Variable type.
        """
        if var_name in self.initialized_variables:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Variable redefinition", Exception(f"Variable '{var_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.initialized_variables[var_name] = var_type


    def push_back_uninitialized_variable(self, var_name, var_type):
        """
        Push back initialised variable into variable list.
        """
        if var_name in self.uninitialized_variables:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Variable redefinition", Exception(f"Variable '{var_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.uninitialized_variables[var_name] = var_type


    def check_single_assign_types(self, node):
        """
        Checks assignment types in the AST node.
        :param node: The AST node to check.
        """
        for assignment in node:
            if assignment is not None:
                single_assignment = assignment['single_value_assignment']
                var_value_key = single_assignment['value']  # Get the variable type from the declaration.

                if 'variable' in var_value_key and var_value_key['variable'] is not None:
                    self.check_variable_assignment_types(single_assignment)  # Check if variable assignment has correct type.
                else:
                    self.check_value_assignment_types(single_assignment)  # Check if value assignment has correct type.


    def check_value_assignment_types(self, variable):
        """
        Checks value assignment in the AST node.
        :param variable: The variable to check.
        """
        var_name = variable['variable']  # Get the variable name from the declaration.
        var_type = {} # Variable type to be checked.

        # Get the variable type from our variable lists
        if var_name in self.uninitialized_variables:
            var_type = self.uninitialized_variables[var_name]
        elif var_name in self.initialized_variables:
            var_type = self.initialized_variables[var_name]
        else:
            print_status("Undefined", Exception(f"'{var_name}' does not exist"))  # throw error if variable does not exist

        new_value_key = variable['value']  # Get the variable type from the declaration.
        new_value_type = {}  # The value type to be checked.
        new_value = {}  # The value of the variable, used for errors.

        if 'int_value' in new_value_key and new_value_key['int_value'] is not None:
            new_value_type = 'integer'  # Get the variable type from the declaration.
            new_value = new_value_key['int_value']

        if 'boolean_value' in new_value_key and new_value_key['boolean_value'] is not None:
            new_value_type = 'boolean'  # Get the variable type from the declaration.
            new_value = new_value_key['boolean_value']

        if 'char_value' in new_value_key and new_value_key['char_value'] is not None:
            new_value_type = 'char'  # Get the variable type from the declaration.
            new_value = new_value_key['char_value']

        if 'str_value' in new_value_key and new_value_key['str_value'] is not None:
            new_value_type = 'string'  # Get the variable type from the declaration.
            new_value = new_value_key['str_value']

        if new_value_type != var_type:
            print_status("Assign type", Exception(f"'{var_name}' has wrong type of assignment: '{new_value}' is not '{var_type}' "))  # throw error if types do not match

        if var_name in self.uninitialized_variables:
            self.push_back_initialized_variable(var_name, var_type)  # Variable is not initialized, add to initialized variables.
            del self.uninitialized_variables[var_name]  # And remove from uninitialized variables.


    def check_variable_assignment_types(self, variable):
        """
        Checks variable assignment in the AST node.
        :param variable: The variable to check.
        """
        var_name = variable['variable']  # Get the variable name from the declaration.
        var_type = {}  # Variable type to be checked.

        # Get the variable type from our variable lists
        if var_name in self.uninitialized_variables:
            var_type = self.uninitialized_variables[var_name]
        elif var_name in self.initialized_variables:
            var_type = self.initialized_variables[var_name]
        else:
            print_status("Undefined", Exception(f"'{var_name}' has not been defined yet"))  # throw error if variable does not exist

        new_var_key = variable['value']  # Get the variable type from the declaration.
        new_var_name = new_var_key['variable']  # Get the variable name of the assigned variable.
        new_var_type = {}  # Type of the assigned variable.

        # Get the variable type from our variable lists
        if new_var_name in self.uninitialized_variables:
            new_var_type = self.uninitialized_variables[new_var_name]
            print_status("Undefined", Exception(
                f"Cannot assign '{new_var_name}' to '{var_name}', '{new_var_name}' has not been defined yet"))  # throw error if variable has not been defined yet
        elif new_var_name in self.initialized_variables:
            new_var_type = self.initialized_variables[new_var_name]
        else:
            print_status("Undefined", Exception(f"Cannot assign '{new_var_name}' to '{var_name}', '{new_var_name}' does not exist"))  # throw error if variable does not exist

        if new_var_type != var_type:
            print_status("Assign var type", Exception(
                f"'{var_name}' has wrong type of assignment : '{new_var_name}' is not '{var_type}', it is '{new_var_type}' "))  # throw error if types do not match

        if var_name in self.uninitialized_variables:
            self.push_back_initialized_variable(var_name, var_type)  # Variable is not initialized, add to initialized variables.
            del self.uninitialized_variables[var_name]  # And remove from uninitialized variables.

    def validate_expression(self, expression, defined_variables):
        """
        Validates an expression within a variable declaration.
        """
        if 'arith_expression' in expression:
            # If the expression is an arithmetic expression, validate it.
            self.validate_arithmetic(expression['arith_expression'], defined_variables)

    def validate_arithmetic(self, arith_expression, defined_variables):
        """
        Validates the structure of an arithmetic expression.
        """
        if 'left' in arith_expression:
            # Validate the left side of the arithmetic expression.
            self.validate_factor(arith_expression['left']['factor'], defined_variables)
        for right in arith_expression.get('right', []):
            # Iterate and validate each 'right' element in the expression.
            self.validate_factor(right['factor'], defined_variables)

    def validate_factor(self, factor, defined_variables):
        """
        Validates a single factor in an arithmetic expression.
        """
        if 'simple' in factor and 'value' in factor['simple']:
            # Retrieve the value from the factor if it is simple and has a value.
            value = factor['simple']['value']
            if isinstance(value, str) and value not in defined_variables:
                # If the value is a string and not defined in the list of variables, raise an error.
                print_status("Usage of variables before definition", Exception(f"Variable '{value}' used before declaration."))

    def check_zero_division(self, node):
        """
        Ensures all variables are defined before use.
        :param node: The AST node to check.
        """
        # Implementation needed based on AST node structure
        pass

    def save_sem_checked_ast(self, output_file):
        """
        Saves the semantically checked AST to a file, typically in JSON format.
        :param output_file: Path to the output file.
        """
        if self.ast is None:
            print_status("AST Availibility", Exception("No AST available to save."))
        # Convert the AST to a savable format and save it
        save_data_in_json_format(self.ast, output_file)
        print_status(f"Semantically checked AST saved in {output_file}", True)
