from logger.logger import print_status
from src.semantic_analyzer.declarations import DeclarationsAnalyzer
from src.semantic_analyzer.assignments import AssignmentsAnalyzer
from src.semantic_analyzer.arrays import ArrayAnalyzer


class StatementsAnalyzer:
    def __init__(self):
        """
        Initializes the statement analyzer.
        """
        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.depth = 0

    def analyze(self, statements, initialized_variables, uninitialized_variables, depth=0):
        """
        Performs semantic analysis on the statements to ensure variable declarations and uses are valid.
        :param statements: Statements node.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on statements...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.depth = depth + 1

        for control_statement in statements:
            if 'Decision_Making_Control_Statements' in control_statement and control_statement['Decision_Making_Control_Statements'] is not None:
                decision_statement = control_statement['Decision_Making_Control_Statements']

                if 'Simple_if_statement' in decision_statement and decision_statement['Simple_if_statement'] is not None:
                    simple_if_statement = decision_statement['Simple_if_statement']

                    if 'if_body_curly_braces' in simple_if_statement and simple_if_statement['if_body_curly_braces'] is not None:
                        self.check_types(simple_if_statement['if_body_curly_braces']['condition'], 0)  # Check the types of the if statement.
                        self.check_statement_body(simple_if_statement['if_body_curly_braces']['body'])  # Check the body of the if statement.
                        self.delete_scoped_data()
                    continue

                elif 'If_else_statement' in decision_statement and decision_statement['If_else_statement'] is not None:
                    if_else_statement = decision_statement['If_else_statement']

                    if 'if_body_curly_braces' in if_else_statement and if_else_statement['if_body_curly_braces'] is not None:
                        self.check_types(if_else_statement['if_body_curly_braces']['condition'],0)  # Check the types of the if statement.
                        self.check_statement_body(if_else_statement['if_body_curly_braces']['body'])  # Check the body of the if statement.
                        self.delete_scoped_data()
                    if 'else_body_curly_braces' in if_else_statement and if_else_statement['else_body_curly_braces'] is not None:
                        self.check_statement_body(if_else_statement['else_body_curly_braces']['body'])  # Check the body of the if statement.
                        self.delete_scoped_data()
                    continue

                #elif 'while_loop' in decision_statement and decision_statement['while_loop'] is not None:
                    #while_loop = decision_statement['while_loop']

                    #self.check_types(decision_statement['while_loop']['condition'], 1)  # Check the types of the while_loop statement.
                    #self.check_statement_body(decision_statement['while_loop']['body'])  # Check the body of the while_loop statement.
                    #self.delete_scoped_data()
                    #continue

        print_status("Semantic analysis on statements completed.", True)

        return [self.initialized_variables, self.uninitialized_variables]

    def delete_scoped_data(self):
        """
        Gets rid of the scoped data, when leaving the scope
        """

        self.initialized_variables = {key: value for key, value in self.initialized_variables.items() if key[1] <= self.depth - 1}  # Remove scoped initialized variables
        self.uninitialized_variables = {key: value for key, value in self.uninitialized_variables.items() if key[1] <= self.depth - 1}  # Remove scoped uninitialized variables
        array_analyzer = ArrayAnalyzer()
        array_analyzer.remove_unscoped_arrays(self.depth)  # Remove scoped arrays

    def check_types(self, statements, statement_type):
        """
        Checks types in the AST node.
        :param statements: The statements to check.
        :param statement_type: The type in which the condition shall be checked. 0: if-statement, 1: while-statement
        """

        pass

        '''
        var1 = statements['value1']['variable']  # Get the first variable name.
        var2 = statements['value2']['variable']  # Get the second variable name.

        var1_type = self.get_variable_type(var1, 1)  # Get the first variable type.
        var2_type = self.get_variable_type(var2, 1)  # Get the second variable type.

        if var1_type != var2_type:
            if statement_type == 0:
                print_status("If type", Exception(f"If-Statement: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))
            elif statement_type == 1:
                print_status("If type", Exception(f"While-Loop: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))
        '''

    def check_condition(self, statements):
        """
        Checks types in the AST node.
        :param statements: The statements to check.
        """

        var1 = statements['value1']['variable']  # Get the first variable name.
        var2 = statements['value2']['variable']  # Get the second variable name.

        var1_type = self.get_variable_type(var1, 1)  # Get the first variable type.
        var2_type = self.get_variable_type(var2, 1)  # Get the second variable type.

        if var1_type != var2_type:
            print_status("If type", Exception(f"If-Statement: '{var1}' and '{var2}' don't have the same type: '{var1_type}' and '{var2_type}' "))

    def check_statement_body(self, body):
        """
        Performs semantic analysis on the body to ensure variable declarations and uses are valid.
        :param body: Statement body node.
        """

        for block in body:
            if 'Declarations' in block and block['Declarations'] is not None:
                declarations_analyzer = DeclarationsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables] = declarations_analyzer.analyze(block['Declarations'], self.initialized_variables, self.uninitialized_variables, self.depth)  # Initialize a dictionary to track defined variables.
                # Combine scope variables and global variables, so that both can be used in further assignments and statements
                continue
            elif 'Assignments' in block and block['Assignments'] is not None:
                assignments_analyzer = AssignmentsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables] = assignments_analyzer.analyze(block['Assignments'], self.initialized_variables, self.uninitialized_variables, self.depth)  # Make sure that assignments are correct.
                continue
            elif 'Statements' in block and block['Statements'] is not None:
                statements_analyzer = StatementsAnalyzer()
                [self.initialized_variables, self.uninitialized_variables] = statements_analyzer.analyze(block['Statements'], self.initialized_variables, self.uninitialized_variables, self.depth)  # Make sure that assignments are correct.
                continue

    def get_variable_type(self, var_name, check_defined):
        """
        Get a variable type of the variable lists.
        :param var_name: Variable name.
        :param check_defined: Check if variable has been defined yet.
        :return var_type: Variable type.
        """

        var_type = 'none'  # Variable type to be returned.

        for dep in range(self.depth-1, -1, -1):
            if (var_name, dep) in self.uninitialized_variables:
                print_status("Undefined", Exception(
                    f"Cannot use '{var_name}' in a statement, '{var_name}' has not been initialised yet"))  # throw error if variable has not been defined yet
            elif (var_name, dep) in self.initialized_variables:
                var_type = self.initialized_variables[(var_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Variable '{var_name}' does not exist"))  # throw error if variable does not exist

