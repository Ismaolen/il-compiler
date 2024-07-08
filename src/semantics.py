from logger.logger import print_status
from src.semantic_analyzer.declarations import DeclarationsAnalyzer
from src.semantic_analyzer.assignments import AssignmentsAnalyzer
from src.semantic_analyzer.statements import StatementsAnalyzer
from src.semantic_analyzer.zero_division import ZeroDivisionAnalyzer
from src.semantic_analyzer.prints import PrintAnalyzer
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
        self.initialized_arrays = {}
        self.uninitialized_arrays = {}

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
                [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays] = declarations_analyzer.analyze(block['Declarations'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays)  # Initialize a dictionary to track defined variables.
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                assignments_analyzer = AssignmentsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays] = assignments_analyzer.analyze(block['Assignments'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays)  # Make sure that assignments are correct.
                continue
            elif 'Statements' in block and block['Statements'] is not None:
                statements_analyzer = StatementsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays] = statements_analyzer.analyze(block['Statements'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays)  # Make sure that statements are correct.
                continue
            elif 'PrintStatements' in block and block['PrintStatements'] is not None:
                print_analyzer = PrintAnalyzer()
                print_analyzer.analyze(block['PrintStatements'], self.initialized_variables, self.uninitialized_variables, self.initialized_arrays, self.uninitialized_arrays)  # Make sure that print statements are correct.
                continue

        #zero_division_analyzer = ZeroDivisionAnalyzer()
        #zero_division_analyzer.analyze(self.ast)

        print_status("Semantic analysis completed.", True)

    def save_sem_checked_ast(self, output_file):
        """
        Saves the semantically checked AST to a file, typically in JSON format.
        :param output_file: Path to the output file.
        """
        if self.ast is None:
            print_status("AST Availability", Exception("No AST available to save."))
        # Convert the AST to a savable format and save it
        save_data_in_json_format(self.ast, output_file)
        print_status(f"Semantically checked AST saved in {output_file}", True)
