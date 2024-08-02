import json
import os
import textx
from textx import get_children_of_type, get_metamodel
from textx.export import metamodel_export

from logger.logger import print_status
from src.data_storage import save_data_in_json_format, load_file


class Parser:
    def __init__(self, grammar_file):
        """
        Initializes the parser with a grammar file.
        :param grammar_file: Path to the textX grammar file.
        """
        self.grammar_file = grammar_file  # Store the path to the grammar file.
        self.metamodel = None  # will hold the grammar structure.
        self.ast = None  # will hold the parsed abstract syntax tree (AST).

    def load_grammar(self):
        """
        Loads the metamodel from the textX grammar file.
        """
        if not os.path.exists(self.grammar_file):  # Check if the grammar file exists, raise an error if not.
            # raise FileNotFoundError(f"Grammar file {self.grammar_file} not found.")
            print_status("Loading Grammar file", FileNotFoundError(f"Grammar file {self.grammar_file} not found."))
        # Load the grammar file into a metamodel using textX.
        self.metamodel = textx.metamodel_from_file(self.grammar_file, debug=False)
        metamodel_export(self.metamodel, 'data/ast_dot_files/hello_meta.dot')

        print_status(f"Grammar successfully loaded from file: {self.grammar_file}.", True)

    def parse(self, source_code_file):
        """
        Parses the source code and creates the AST.
        :param source_code_file: Path to the source code file.
        """
        if self.metamodel is None:
            print_status("Loading Metamodel", Exception("Metamodel is not loaded. Please load the grammar first."))

        # Open the source code file and read its content
        source_text = load_file(source_code_file)
        print_status(f'Successfully loaded source code from filename: {source_code_file}', True)

        # Parse the source text into an AST using the loaded metamodel.
        # print(source_text)
        # self.ast = self.metamodel.model_from_str(source_text)  # , debug=False)
        self.ast = self.metamodel.model_from_str(source_text, debug=False)

        print_status("Parsing completed.", True)

    def save_ast(self, output_file):
        """
        Saves the AST in a JSON-serializable format.
        """
        if self.ast is None:
            # Check if the AST exists; if not, raise an error.
            print_status("Parsing.", Exception("No AST to save"))

        # Convert the AST to a dictionary format suitable for serialization.
        ast_dict = self.ast_to_dict(self.ast)
        # Write the dictionary to a file in JSON format with pretty printing.
        save_data_in_json_format(ast_dict, output_file)
        print_status(f"Data saved to {output_file}", True)

    def ast_to_dict(self, node):
        """
        Recursively convert the AST nodes to a dictionary, ensuring all values are JSON serializable.
        Avoid infinite recursion by tracking processed nodes and exclude non-serializable properties.
        """
        if isinstance(node, list):
            # If the node is a list, apply this function recursively to each element
            return [self.ast_to_dict(item) for item in node]
        if hasattr(node, '__dict__'):
            # If the node is an object, iterate through its dictionary to process each attribute
            result = {}
            for key, value in node.__dict__.items():
                # Ignore private attributes, callable attributes, and the parent attribute
                if key.startswith('_') or key == 'parent':
                    continue
                # Recursively process each attribute and add to result dictionary
                # print(key)
                # Bestimmte Einträge ignorieren, die nicht initialisiert wurden für bessere AST-Sichtbarkeit.
                if self.ignore_not_initialize_entries(key, value):
                    continue
                result[key] = self.ast_to_dict(value)
            return result
        else:
            # Return the node as is if it's a basic type (int, str, float, bool) or convert to string if not
            # print(node)
            # return node
            if node is None:
                return "None"
            else:
                return node
            # return "None" if node is null else node

    def ignore_not_initialize_entries(self, key, value):
        # Ignorieren von nicht gesetzten Einträgen für bessere Sichtbarkeit in AST
        if (key in {'expression', 'int_value', 'boolean_value', 'char_value',
                        'str_value', 'variable', 'value',
                    'condition', 'variable_index', 'integer_index', 'Jump_statements',
                    'Return',
                    'array_parameter'
                    }
                    and value in {None}):

                # Es besteht das Problem, dass Werte,
                # die mit 0 initialisiert wurden, auch wieder gelöscht
                # werden, was sich später als nachteilig erweisen kann.
            return True

        if isinstance(key, dict):
            if key in {'left'} and value in {None}:
                return True

        if (key in {'Less_than', 'Greater_than', 'Less_than_or_equal_to',
                    'Greater_than_or_equal_to', 'Equal_to', 'Not_equal_to',
                    'logical', 'decrement', 'increment'} and value is ""):
            return True

        if (key in {'variable_declaration_with_single_value_initialization',
                    'variable_declaration_with_arithmetic_operations',
                    'array_declaration_without_initialization',
                    'array_declaration_with_initialization',
                    'single_value_assignment',
                    'assignment_with_arithmetic_operations',
                    'variable_declaration_without_initialization',
                    'If_else_statement',
                    'Simple_if_statement',
                    'if_body_single_line',
                    'if_body_curly_braces',
                    'else_body_curly_braces',
                    'else_body_single_line',
                    'array_assignment_with_arithmetic_operations',
                    'array_single_value_assignment',
                    'Loop_Control_Statements',
                    'Decision_Making_Control_Statements',
                    'While_Loop_single_line',
                    'While_Loop_curly_braces',
                    'For_Loop_curly_braces', 'iteration',
                    'array_declaration_without_initialization_extern',
                    'variable_declaration_without_initialization_extern',
                    'externDeclaration',
                    'variable_declaration_with_function_call',
                    'Function_calls',
                    'variable_assignment_with_function_call'}
                and value is None):
            # Es besteht das Problem, dass Werte,
            # die mit 0 initialisiert wurden, auch wieder gelöscht
            # werden, was sich später als nachteilig erweisen kann.
            return True

        # Ignorieren von Listen, die nicht gesetzt sind, für eine bessere Sichtbarkeit
        # in den AST not value, um zu prüfen, ob die übergebene Liste leer ist.
        if key in {'Statements', 'Declarations', 'rights', 'ops', 'Assignments', 'PrintStatements', 'operator'
                   , 'array_declaration_without_initialization_extern',
                   'variable_declaration_without_initialization_extern', 'Function', 'Parameters'} and not value:
            # print(value)
            # print(key)
            return True
        else:
            return False
