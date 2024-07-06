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
        print(source_text)
        # self.ast = self.metamodel.model_from_str(source_text)  # , debug=False)
        self.ast = self.metamodel.model_from_str(source_text, debug=True)

        # self.print_ast(self.ast)

        # model_ast_data = self.collect_ast_data(self.ast)
        model_ast_data = self.ast_to_dict(self.ast)
        save_data_in_json_format(model_ast_data, "data/json_asts/ast2.json")

        exit(0)

        # print_status("Parsing completed.", True)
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
            if node is None:
                return "None"
            else:
                return node
            # return "None" if node is None else node

    def ignore_not_initialize_entries(self, key, value):
        # Ignorieren von nicht gesetzten Einträgen für bessere Sichtbarkeit in AST
        if (key in {'int_value', 'expression', 'boolean_value', 'char_value',
                    'str_value', 'value', 'variable'}
                and value in {None, 0, ""}):
            # Es besteht das Problem, dass Werte,
            # die mit 0 initialisiert wurden, auch wieder gelöscht
            # werden, was sich später als nachteilig erweisen kann.
            return True

        if (key in {'variable_declaration_with_single_value_initialization',
                    'variable_declaration_with_arithmetic_operations',
                    'array_declaration_without_initialization',
                    'array_declaration_with_initialization',
                    'single_value_assignment',
                    'assignment_with_arithmetic_operations',
                    'variable_declaration_without_initialization'}
                and value is None):
            # Es besteht das Problem, dass Werte,
            # die mit 0 initialisiert wurden, auch wieder gelöscht
            # werden, was sich später als nachteilig erweisen kann.
            return True

        # Ignorieren von Listen, die nicht gesetzt sind, für eine bessere Sichtbarkeit
        # in den AST not value, um zu prüfen, ob die übergebene Liste leer ist.
        if key in {'Statements', 'Declarations', 'rights', 'ops', 'Assignments'} and not value:
            # print(value)
            # print(key)
            return True
        else:
            return False

    def collect_ast_data(self, node, processed_nodes=None):
        if processed_nodes is None:
            processed_nodes = set()

        node_id = id(node)  # Eindeutige ID des Knotens basierend auf seiner Speicheradresse

        if node_id in processed_nodes:
            print(f"Already processed node {node_id}")
            return
        processed_nodes.add(node_id)

        ast_data = {}
        if hasattr(node, '__dict__'):
            for key, value in node.__dict__.items():
                # key.startswith('_')
                # Um bestimmte Informationen zu ignorieren wie start und end Position von jede variable, dadurch wird der ast übersichtlicher.
                # Aktuell sind diese informationen nicht relevant.
                # "_tx_position": "13",
                # "_tx_position_end": "16"
                # "_tx_filename": "None",
                # "_tx_metamodel": # dass soll auch ignoriert werden, da das Informationen über die textX Grammatik beinhaltet, die mit dem parsen erstmal keine zutun haben
                # "_tx_model_params": { # das soll auch ignoriert werden, da das keine code inhalte hat.

                if key == 'parent':  # Ignoriere das 'parent'-Attribut, um zirkuläre Referenzen zu vermeiden
                    continue
                if isinstance(value, list):
                    ast_data[key] = [self.collect_ast_data(item, processed_nodes) for item in value]
                elif hasattr(value, '__dict__') or hasattr(value, '__iter__') and not isinstance(value, str):
                    ast_data[key] = self.collect_ast_data(value, processed_nodes)
                else:
                    ast_data[key] = str(value)  # Konvertiere nicht-serialisierbare Objekte zu String
                    # TypeError: Object of type getset_descriptor is not JSON serializable
                # print(ast_data[key], "\n")
        return ast_data

    def print_ast(self, node):
        # print(node.__dict__)
        # print(id(node))
        # print(dir(node))
        for attribut in dir(node):
            # print(dir(f"{node}.{attribut}"))
            # print(f"attribut: {node}.{attribut}")
            # Zugriff auf das Attribut über dessen Namen als String
            attribut_value = getattr(node, attribut)

            # Drucke den Namen des Attributs und seinen Wert
            print(f"Attribut {attribut}: {attribut_value}\n")

            # Wenn das Attribut ein Dictionary ist, drucke seine Schlüssel-Wert-Paare
            if isinstance(attribut_value, dict):
                print(f"Dictionary: Schlüssel-Werte von {attribut}: {attribut_value.items()}\n")
            # Wenn das Attribut ein Liste ist, drucke seine Schlüssel-Wert-Paare
            if isinstance(attribut_value, list):
                print(f"Liste: Schlüssel-Werte von {attribut}: {attribut_value}\n")
            # for sub_attribut in dir(attribut):
            # print(f"sub_attribut: {node}.{attribut}.{sub_attribut}")

        print(hasattr(node, '__dict__'))

    def print_ast_details(self, node, indent=0, processed_nodes=None):
        """
        Recursive function to print all details of a node in the AST, including all attributes
        and nested structures, while avoiding infinite recursion due to circular references.
        """
        if processed_nodes is None:
            processed_nodes = set()

        indent_str = '' * indent  # Erzeugt Einrückungen für bessere Lesbarkeit
        node_id = id(node)  # Eindeutige ID des Knotens basierend auf seiner Speicheradresse

        if node_id in processed_nodes:
            print(f"{indent_str}Already processed node {node_id}")
            return
        processed_nodes.add(node_id)

        if hasattr(node, '__dict__'):
            # Der Knoten ist ein Objekt mit Attributen
            for key, value in node.__dict__.items():
                if key == 'parent':  # Ignoriere das 'parent'-Attribut, um zirkuläre Referenzen zu vermeiden
                    continue
                print(f"{indent_str}{key}:")
                if hasattr(value, '__dict__') or isinstance(value, list):
                    # Wert ist ein komplexes Objekt oder eine Liste
                    self.print_ast_details(value, indent + 1,
                                           processed_nodes)  # Rekursiver Aufruf mit erhöhter Einrückung
                else:
                    # Einfacher Typ, direkt ausdrucken
                    print(f"{indent_str}    {value}")
        elif isinstance(node, list):
            # Der Knoten ist eine Liste, jedes Element wird einzeln behandelt
            for i, item in enumerate(node):
                print(f"{indent_str}Element {i}:")
                self.print_ast_details(item, indent + 1, processed_nodes)  # Rekursiver Aufruf für jedes Element
        else:
            # Der Knoten ist ein Basisdatentyp, direkt ausdrucken
            print(f"{indent_str}{node}")

    def output_attribute(self, objekt):
        attribute = dir(objekt)
        for attribut in attribute:
            attribut_wert = getattr(objekt, attribut)
            print(f"Name: {attribut}")
            print(f"Typ: {type(attribut_wert)}")
            print(f"Dokumentation: {attribut_wert.__doc__}\n")

    def ast_to_dict_debug(self, node):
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
                # key.startswith('_')
                # Um bestimmte Informationen zu ignorieren wie start und end Position von jede variable,
                # dadurch wird der ast übersichtlicher.
                # Aktuell sind diese informationen nicht relevant.
                # "_tx_position": "13",
                # "_tx_position_end": "16"
                # "_tx_filename": "None",
                # "_tx_metamodel": # dass soll auch ignoriert werden, da das Informationen über die
                # textX Grammatik beinhaltet, die mit dem parsen erstmal keine zutun haben
                # "_tx_model_params": { # das soll auch ignoriert werden, da das keine code inhalte hat.
                # vgl. test case: data/diffs/key_starts_with_underscore/ast1.json with data/diffs/key_starts_with_underscore/ast2.json
                if key.startswith('_'):
                    continue

                # um parent Einträge wie "parent": nicht zu den ast
                # hinzufügen, da diese parent nodes bereit bearbeitet
                # wurden und textX sendet nun einen Referenz auf dem Parent node. Wir mussen diese
                # Eintrag bzw. Parent ignorieren, da das zu eine Endlosen schleife bei arthmetischen operationen führt,
                # beispielsweise wir haben, x = y + z, dabei hat y ein parent eintrag der auf z zeigt und wenn wir den abrufen, hat dann z ein parent der auf y zeigt und dann y hat wieder ein eintrag der auf z zeigt und somit landet das programm in eine teufelkreis der nie aufhört, und wird damit folgende fehler verursacht:
                # RecursionError: maximum recursion depth exceeded while calling a Python object. Deshalt soll diese Eintrag ignoriert werden.
                # vgl. data/diffs/key_equal_parent/ast2.json with data/diffs/key_equal_parent/ast1.json
                # RecursionError: maximum recursion depth exceeded while calling a Python object
                if key == 'parent':
                    continue
                # Recursively process each attribute and add to result dictionary
                result[key] = self.ast_to_dict(value)
                print(result, "\n")
            return result
        else:
            # Return the node as is if it's a basic type (int, str, float, bool) or convert to string if not
            # wenn wir dies nicht tun werden die verscheidenen Datenwerte nicht gesetzt sondern mit None definiert, wie z.B.
            # Mit diese Fall Betrachtung: "name": "y",
            # Ohne diese Fall Betrachtung: "name": null,
            # vgl. test case: data/diffs/else_case_return_node/ast1.json with data/diffs/else_case_return_node/ast2.json
            if node is None:
                return "None"
            else:
                return node

    def ast_to_dict_1(self, node, processed_nodes=None):
        """
        Recursively convert the AST nodes to a dictionary, ensuring all values are JSON serializable.
        Avoid infinite recursion by tracking processed nodes and exclude non-serializable properties.
        """
        # if processed_nodes is None:
        #    processed_nodes = set()  # Initialize a set to track processed nodes, preventing infinite loops

        node_id = id(node)  # Get the memory address of the node, used as a unique identifier

        # if node_id in processed_nodes:
        # If this node has already been processed, return a placeholder to prevent infinite recursion
        # return f"Cyclic reference to {node.__class__.__name__}"

        # Mark this node as processed by adding its ID to the set
        # if isinstance(node, (list, dict)) or hasattr(node, '__dict__'):
        # processed_nodes.add(node_id)

        if isinstance(node, list):
            # If the node is a list, apply this function recursively to each element
            return [self.ast_to_dict(item) for item in node]
        elif hasattr(node, '__dict__'):
            # If the node is an object, iterate through its dictionary to process each attribute
            result = {}
            for key, value in node.__dict__.items():
                # Ignore private attributes, callable attributes, and the parent attribute

                # key.startswith('_')
                # Um bestimmte Informationen zu ignorieren wie start und end Position von jede variable,
                # dadurch wird der ast übersichtlicher.
                # Aktuell sind diese informationen nicht relevant.
                # "_tx_position": "13",
                # "_tx_position_end": "16"
                # "_tx_filename": "None",
                # "_tx_metamodel": # dass soll auch ignoriert werden, da das Informationen über die
                # textX Grammatik beinhaltet, die mit dem parsen erstmal keine zutun haben
                # "_tx_model_params": { # das soll auch ignoriert werden, da das keine code inhalte hat.
                # vgl. test case: data/diffs/key_starts_with_underscore/ast1.json with data/diffs/key_starts_with_underscore/ast2.json
                if key.startswith('_'):
                    continue
                # um parent Einträge wie "parent": "Cyclic reference to Factor" nicht zu den ast
                # hinzufügen, da diese parent nodes bereit sbearbeitet
                # wurden und textX sendet nun einen Referenz auf dem Parent node. da diese
                # Node_id in den processed_nodes gespeichert wurde, ignoreieren wir diese
                # node und wird ein string f"Cyclic reference to {node.__class__.__name__}"
                # zurück gegeben, sodass paraents nicht nicht nochmal beabeiten mussen und
                # in eine endlose schleife landen.
                # vgl. data/diffs/key_equal_parent/ast2.json with data/diffs/key_equal_parent/ast1.json
                # node_id = id(node)  # Get the memory address of the node, used as a unique identifier
                # RecursionError: maximum recursion depth exceeded while calling a Python object

                if key == 'parent':
                    continue
                # Recursively process each attribute and add to result dictionary
                result[key] = self.ast_to_dict(value)
                print(result[key], "\n")
            return result
        else:
            # Return the node as is if it's a basic type (int, str, float, bool) or convert to string if not
            # print(f"Node is a basic type or non-serializable, returning value.")
            # wenn wir dies nicht tun werden die verscheidenen Datenwerte nicht gesetzt sondern mit None definiert, wie z.B.
            # Mit diese Fall Betrachtung: "name": "y",
            # Mit diese Fall Betrachtung: "name": null,
            # vgl. test case: data/diffs/else_case_return_node/ast1.json with data/diffs/else_case_return_node/ast2.json

            if node is None:
                return "None"
            else:
                return node
