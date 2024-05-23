import json
import os
import textx
from textx import get_children_of_type, get_metamodel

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
        self.metamodel = textx.metamodel_from_file(self.grammar_file)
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
        self.ast = self.metamodel.model_from_str(source_text)
        print_status("Parsing completed.", True)
        return self.ast  # Return the generated AST.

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

    def ast_to_dict(self, node, processed_nodes=None):
        """
        Recursively convert the AST nodes to a dictionary, ensuring all values are JSON serializable.
        Avoid infinite recursion by tracking processed nodes and exclude non-serializable properties.
        """
        if processed_nodes is None:
            processed_nodes = set()  # Initialize a set to track processed nodes, preventing infinite loops

        node_id = id(node)  # Get the memory address of the node, used as a unique identifier
        if node_id in processed_nodes:
            # If this node has already been processed, return a placeholder to prevent infinite recursion
            return f"Cyclic reference to {node.__class__.__name__}"

        # Mark this node as processed by adding its ID to the set
        if isinstance(node, (list, dict)) or hasattr(node, '__dict__'):
            processed_nodes.add(node_id)

        if isinstance(node, list):
            # If the node is a list, apply this function recursively to each element
            return [self.ast_to_dict(item, processed_nodes) for item in node]
        elif hasattr(node, '__dict__'):
            # If the node is an object, iterate through its dictionary to process each attribute
            result = {}
            for key, value in node.__dict__.items():
                # Ignore private attributes, callable attributes, and the parent attribute
                if key.startswith('_') or callable(getattr(node, key)) or key == 'parent':
                    continue
                # Recursively process each attribute and add to result dictionary
                result[key] = self.ast_to_dict(value, processed_nodes)
            return result
        elif hasattr(node, '__iter__') and not isinstance(node, str):
            # If the node is an iterable (like a tuple), process each item except if it's a string
            return [self.ast_to_dict(item, processed_nodes) for item in node]
        else:
            # Return the node as is if it's a basic type (int, str, float, bool) or convert to string if not
            return node if isinstance(node, (int, str, float, bool)) else str(node)
