from logger.logger import print_status
from src.data_storage import load_data_from_json, save_data_in_json_format

"""
### Kriterien für die semantische Analyse

Für das gegebene Abstract Syntax Tree (AST) werden folgende semantische Prüfungen durchgeführt werden:

1. **Deklarations- und Zuweisungskonflikte**: ✓
    - Prüfen, ob Variablen mehrfach deklariert werden (siehe check_duplicate_declarations).
    - Sicherstellen, dass Variablen nur einmal deklariert werden (siehe check_duplicate_declarations).

2. **Typüberprüfung**: 
    - Prüfen, ob die angegebenen Typen bei der Deklaration  ✓
    von Variablen bzw. Arrays in b-minor unterstützt werden (Wird bereits von textX unterstützt sehe types.tx "type=Type").
    Wenn nicht der richtige Type angegeben wird kommt folgendes raus:  
    textx.exceptions.TextXSyntaxError: None:7:4: Expected 'integer' or 'boolean' or 'char' or 'string' or 'array' => 'ations x: *intege = 0'
    - Sicherstellen, dass die bei der Deklaration zugewiesenen Werte den 
    angegebenen Typen der Variablen entsprechen. 
    (Das kann man auch mit TextX machen, indem man für jeden Typ eine eigene Declaration-Eintrag macht,     
    aber das ist umständlich in TextX aber in Python viel einfacher.)

3. **Initialisierungsüberprüfung**:
    - Prüfen, ob Variablen vor ihrer Verwendung initialisiert wurden (Siehe check_initialization_before_use).

4. **Bereichsprüfung (Scope)**:
    - Sicherstellen, dass Variablen nur innerhalb ihres Gültigkeitsbereichs verwendet werden (check_scope_rules).
    - Überprüfen, dass in Blöcken (z.B. innerhalb von If-Anweisungen) definierte Variablen korrekt behandelt werden.

5. **Array-Prüfungen**:
    - Sicherstellen, dass Array-Größen positiv sind.
    - Überprüfen, dass Array-Initialisierungen korrekt sind und den deklarierten Typen und Größen entsprechen.

6. **Ausdrucksüberprüfung**:
    - Überprüfen, dass arithmetische und logische Ausdrücke korrekt sind.
    - Sicherstellen, dass alle in Ausdrücken verwendeten Variablen deklariert und initialisiert wurden.

7. **Kontrollflussprüfungen**:
    - Sicherstellen, dass If-Anweisungen und andere Kontrollstrukturen logisch korrekt sind (check_control_flow_validity).
    - Überprüfen, dass Bedingungen in Kontrollstrukturen gültige Ausdrücke sind.

https://www.w3schools.com/python/python_ref_dictionary.asp
"""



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

        nodes = self.ast['Model']

        self.check_duplicate_declarations(nodes)

        print_status("Performing semantic analysis...", True)

        for block in self.ast['Model']:
            if 'Declarations' in block and block['Declarations'] is not None:
                self.get_defined_variables(block['Declarations']) # Initialize a dictionary to track defined variables.
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                self.check_assign_types(block['Assignments'])  # Make sure that assignments are correct.
                continue

        print_status("Semantic analysis completed.", True)


    def get_defined_variables(self, node):
        """
        Initialize a dictionary to track defined variables.
        :param node: Declaration node.
        """

        for declaration in node:
            if ('variable_declaration_without_initialization' in declaration and
                    declaration['variable_declaration_without_initialization'] is not None):

                variable = declaration['variable_declaration_without_initialization']
                var_name = variable['name']  # Get the variable name from the declaration.
                var_type = variable['type']  # Get the variable type from the declaration.
                self.push_back_uninitialized_variable(var_name, var_type)
                continue
            elif ('variable_declaration_with_single_value_initialization' in declaration and
                    declaration['variable_declaration_with_single_value_initialization'] is not None):

                variable = declaration['variable_declaration_with_single_value_initialization']
                self.check_decl_types(variable)  # Check if variable declaration has correct type.
                var_name = variable['name']  # Get the variable name from the declaration.
                var_type = variable['type']  # Get the variable type from the declaration.
                self.push_back_initialized_variable(var_name, var_type)
                continue
            elif ('variable_declaration_with_arithmetic_operations' in declaration and
                    declaration['variable_declaration_with_arithmetic_operations'] is not None):

                expression = declaration['variable_declaration_with_arithmetic_operations']
                var_name = expression['name']  # Get the variable name from the declaration.
                var_type = expression['type']  # Get the variable type from the declaration.
                self.push_back_initialized_variable(var_name, var_type)
                self.check_arithmetic_types(var_name, expression['expression'])  # Check if variable declaration operation has correct type.
                continue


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
        :param var_name: Variable name.
        :param var_type: Variable type.
        """
        if var_name in self.uninitialized_variables:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Variable redefinition", Exception(f"Variable '{var_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.uninitialized_variables[var_name] = var_type

    def get_variable_type(self, var_name, check_defined):
        """
        Get a variable type of the variable lists.
        :param var_name: Variable name.
        :param check_defined: Check if variable has been defined yet.
        :return var_type: Variable type.
        """
        var_type = 'none'  # Variable type to be returned.

        if var_name in self.uninitialized_variables:
            var_type = self.uninitialized_variables[var_name]
            if check_defined:
                print_status("Undefined", Exception(f"Cannot assign '{var_name}' to a variable, '{var_name}' has not been initialised yet"))  # throw error if variable has not been defined yet
            return var_type
        elif var_name in self.initialized_variables:
            var_type = self.initialized_variables[var_name]
            return var_type
        else:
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

        self.check_arithmetic_types(var_name, node['expression'])   # Test the arithmetic expression.


    def check_arithmetic_types(self, var_name, node):
        """
        Checks arithmetic assignment types in the AST node.
        :param var_name: The variable to check type against.
        :param node: The AST node to check.
        """
        if 'left' in node and node['left'] is not None:  # if it is the base left
            left_val = node['left']['left']['value']  # Get the left value
            right_node = node['rights']  # Get the right node
        else:  # if it is a left in the rights
            left_val = node[0]['left']['value']  # Get the left value
            right_node = node[0]['rights']  # Get the right node

        if 'variable' in left_val and left_val['variable'] is not None:
            self.check_arithmetic_variable_assignment_types(var_name, left_val)  # Check if variable assignment has correct type.
        else:
            self.check_arithmetic_value_assignment_types(var_name, left_val)  # Check if value assignment has correct type.

        if 'rights' in right_node[0] and right_node[0] is not None:  # If other right exist, we need to go deeper
            self.check_arithmetic_types(var_name, right_node)

        if 'left' in right_node[0] and right_node[0] is not None:  # If no right but left exist, we hit the bottom
            right_val = right_node[0]['left']['value']
            if 'variable' in right_val and right_val['variable'] is not None:
                self.check_arithmetic_variable_assignment_types(var_name, right_val)  # Check if variable assignment has correct type.
            else:
                self.check_arithmetic_value_assignment_types(var_name, right_val)  # Check if value assignment has correct type.
        else:  # If no other right is in the right node, we hit the bottom
            right_val = right_node[0]['value']  # Get the right value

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

        [new_value, new_value_type] = self.get_value_and_type(assign_val)  # Get the new value and its type to be checked.

        if new_value_type != var_type:
            print_status("Assign type", Exception(f"'{var_name}' has wrong type of assignment: '{new_value}' is not '{var_type}' "))  # throw error if types do not match


    def check_arithmetic_variable_assignment_types(self, var_name, assign_var):
        """
        Checks variable assignment of a variable.
        :param var: The variable to check type against.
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
        [new_value, new_value_type] = self.get_value_and_type(new_value_key)  # Get the new value and its type to be checked.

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
        var_type = self.get_variable_type(var_name, 0)

        new_var_key = variable['value']  # Get the variable type from the declaration.
        new_var_name = new_var_key['variable']  # Get the variable name of the assigned variable.
        new_var_type = var_type = self.get_variable_type(new_var_name, 1)

        if new_var_type != var_type:
            print_status("Assign var type", Exception(
                f"'{var_name}' has wrong type of assignment : '{new_var_name}' is not '{var_type}', it is '{new_var_type}' "))  # throw error if types do not match

        if var_name in self.uninitialized_variables:
            self.push_back_initialized_variable(var_name, var_type)  # Variable is not initialized, add to initialized variables.
            del self.uninitialized_variables[var_name]  # And remove from uninitialized variables.


    def process_declarations(self, declarations):
        for declaration in declarations:
            variable_name = (
                    declaration.get('variable_declaration_without_initialization', {}).get('name') or
                    declaration.get('variable_declaration_with_single_value_initialization', {}).get('name') or
                    declaration.get('variable_declaration_with_arithmetic_operations', {}).get('name')
            )
            array_name = (
                    declaration.get('array_declaration_without_initialization', {}).get('name') or
                    declaration.get('array_declaration_with_initialization', {}).get('name')
            )
            if variable_name: # check if name is not None
                # Check if a variable with a specific name has already been declared.
                if variable_name in self.declared_variables or variable_name in self.declared_arrays:
                    print_status("Error:\t", Exception(f"Duplicate declaration of variable '{variable_name}'."))
                # Add the variable name to the list to mark it as having already been declared.
                self.declared_variables.append(variable_name)
            if array_name:
                if array_name in self.declared_variables or array_name in self.declared_arrays:
                    print_status("Error:\t", Exception(f"Duplicate declaration of array '{array_name}'."))
                self.declared_arrays.append(array_name)
            # print(variable_name)

    def check_duplicate_declarations(self, models):
        """
        Checks whether variables are declared more than once.
        :return:
        References:
           Safe access nested dictionary key:
                test_dict.get('Gfg', {}).get('is') https://www.geeksforgeeks.org/python-dictionary-get-method/
        """
        for model in models:
            # To check, if the main entry include a specific name and extract it into a separate list.
            if list(model.keys()) == ['Declarations']:
                # print("was")
                declarations = model['Declarations']
                self.process_declarations(declarations)
            if list(model.keys()) == ['Statements']:
                statements = model['Statements']
                for statement in statements:


                    if list(statement.keys()) == ['Decision_Making_Control_Statements']:
                        decision_control_statements = statement['Decision_Making_Control_Statements']
                        if list(decision_control_statements.keys()) == ['Simple_if_statement']:
                            simple_if_statement = decision_control_statements['Simple_if_statement']
                            # print(if_statement)
                            for key, items in simple_if_statement.items():
                                # if isinstance(items, list):
                                if key == 'body':
                                    # print(items)
                                    # It is not required for simple_if_statement because
                                    # we only have one body. We do not have a nested if statement.
                                    self.check_duplicate_declarations_in_body(items)

    def check_duplicate_declarations_in_body(self, body):
        # elif list(node.keys()) == ['Declarations']:
        # To check, if the main entry include a specific name and extract it into a separate list.
        for item in body:
            if list(item.keys()) == ['Declarations']:
                declarations = item['Declarations']

                self.process_declarations(declarations)
            if list(item.keys()) == ['Statements']:
                statements = item['Statements']
                for statement in statements:
                    """
                    We will need this later when we have nested if-statements that have nested 
                    bodies. Therefore, we will reqursivly check all nested body and process 
                    declarations in it and add the declared variables to the to 
                    declared_variables list. At the same time, we will check 
                    if the variables are already declared.
                    """
                    if list(statement.keys()) == ['Decision_Making_Control_Statements']:
                        decision_control_statements = statement['Decision_Making_Control_Statements']
                        if list(decision_control_statements.keys()) == ['Simple_if_statement']:
                            simple_if_statement = decision_control_statements['Simple_if_statement']
                            for key, item in simple_if_statement.items():
                                if key == 'body':
                                    # print(item, "\n1")
                                    self.check_duplicate_declarations_in_body(item)


    def check_type_consistency(self, nodes):
        """
        Checks whether the types of variables and assignments are consistent.
        :param ast:
        :return:
        """
        pass

    def check_initialization_before_use(self, ast):
        """
        Checks whether variables have been initialized before they are used.
        :param ast:
        :return:
        """
        pass

    def check_scope_rules(self, ast):
        """
        Ensures that variables are only used within their scope of validity.
        :param ast:
        :return:
        """
        pass

    def check_array_properties(self, ast):
        """
        Überprüft die Korrektheit von Array-Deklarationen und -Initialisierungen.
        :param ast:
        :return:
        """
        pass

    def check_expression_validity(self, ast):
        """
        Checks the correctness of array declarations and initializations.
        :param ast:
        :return:
        """
        pass

    def check_control_flow_validity(self, ast):
        """
        Ensures that control structures such as If statements are correct.
        :param ast:
        :return:
        """
        pass

    def check_zero_division(self, node):
        """
        Ensures nmo division by zero happens.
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
