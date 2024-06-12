from logger.logger import print_status
from src.semantic_analyzer.declarations import DeclarationsAnalyzer
from src.semantic_analyzer.assignments import AssignmentsAnalyzer
from src.semantic_analyzer.zero_division import ZeroDivisionAnalyzer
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

        print_status("Performing semantic analysis...", True)

        for block in self.ast['Model']:
            if 'Declarations' in block and block['Declarations'] is not None:
                declarations_analyzer = DeclarationsAnalyzer()
                [self.initialized_variable, self.uninitialized_variable] = declarations_analyzer.analyze(block['Declarations'])  # Initialize a dictionary to track defined variables.
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                assignments_analyzer = AssignmentsAnalyzer()
                [self.initialized_variable, self.uninitialized_variable] = assignments_analyzer.analyze(block['Assignments'], self.initialized_variable, self.uninitialized_variable)  # Make sure that assignments are correct.
                continue

        zero_division_analyzer = ZeroDivisionAnalyzer()
        zero_division_analyzer.analyze(self.ast)

        print_status("Semantic analysis completed.", True)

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
