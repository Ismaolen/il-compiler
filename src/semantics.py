from src.data_storage import load_data_from_json, save_data_in_json_format


class SemanticAnalyzer:
    def __init__(self):
        """
        Initializes the semantic analyzer.
        """
        self.ast = None

    def load_ast(self, input_file):
        """
        Loads the AST from a file.
        :param input_file: Path to the file containing the AST.
        """
        self.ast = load_data_from_json(input_file)
        print("AST loaded for semantic analysis.")

    def analyze(self):
        """
        Performs semantic analysis on the AST to ensure variable declarations and uses are valid.
        """

        if self.ast is None:
            # Ensure there is an AST to analyze; raise an error if not
            raise Exception("No AST loaded. Please load an AST before performing analysis.")
        print("Performing semantic analysis...")

        defined_variables = {}  # Initialize a dictionary to track defined variables.
        for declaration in self.ast['declarations']:
            var_name = declaration['name']  # Get the variable name from the declaration.
            var_type = declaration['type']  # Get the variable name from the declaration.
            if var_name in defined_variables:
                # Check if the variable has already been defined, which is not allowed.
                raise Exception(f"Variable '{var_name}' is redefined.")
            # Add the variable to the dictionary of defined variables.
            defined_variables[var_name] = var_type

            if 'init' in declaration and declaration['init'] is not None:
                # If there is an initialization expression, validate it.
                self.validate_expression(declaration['init'], defined_variables)

        print("Semantic analysis completed.")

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
                raise Exception(f"Variable '{value}' used before declaration.")

    def check_types(self, node):
        """
        Checks types in the AST node.
        :param node: The AST node to check.
        """
        # Implementation needed based on AST node structure
        pass

    def check_variable_definitions(self, node):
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
            raise Exception("No AST available to save.")
        # Convert the AST to a savable format and save it
        sem_checked_ast_data = self.ast_to_dict(self.ast)
        save_data_in_json_format(sem_checked_ast_data, output_file)
        print(f"Semantically checked AST saved in {output_file}")

    def ast_to_dict(self, ast):
        """
        Converts the AST into a dictionary for JSON storage.
        This needs to be adapted to your specific AST node types.
        """
        # customization needed!
        return {
            "type": type(ast).__name__,
            "content": str(ast)  # or other specific fields
        }
