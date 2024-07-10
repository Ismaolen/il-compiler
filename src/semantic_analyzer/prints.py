from logger.logger import print_status


class PrintAnalyzer:
    def __init__(self):
        """
        Initializes the print analyzer.
        """

        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.initialized_arrays = {}
        self.uninitialized_arrays = {}
        self.depth = 0

    def analyze(self, print_statement, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Performs semantic analysis on arrays to ensure declarations and uses are valid.
        :param print_statement: Print statement to analyze.
        :param initialized_variables: Initialized variables to be used in printing.
        :param uninitialized_variables: Uninitialized variables to be assigned in printing.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on print statements...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        self.check(print_statement)

        print_status("Semantic analysis on print statements completed.", True)

    def check(self, print_statement):
        """
        Check the print statement.
        :param print_statement: Print_statement.
        """
        for values in print_statement:
            for value in values['values']:

                if 'array' in value and value['array'] is not None:
                    array = self.get_array(value['array'], self.depth)
                    array_name = value['array']
                    if 'variable_index' in value and value['variable_index'] is not None:
                        index_type = self.get_variable_type(value['variable_index'],1)  # Get the value and its type to be checked for every value.
                        if index_type != 'integer':
                            print_status("Index type", Exception(
                                f"'{array_name}' has wrong index for printing: '{value['variable_index']}' is type '{index_type}' and not 'integer' "))
                    elif 'integer_index' in value and value['integer_index'] is not None:
                        array_size = array[1]
                        print_index = value['integer_index']
                        if int(print_index) < 0 or int(print_index) > array_size:
                            print_status("Wrong array index", Exception(f"Printing index of array '{array_name}' has invalid index: '{int(value['integer_index'])}' "))

                elif 'variable' in value and value['variable'] is not None:
                    value_type = self.get_variable_type(value["variable"], 1)  # Get the value and its type to be checked for every value.
                else:
                    [init_value, init_value_type] = self.get_value_and_type(value)  # Get the value and its type to be checked for every value.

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
                        f"Cannot use '{var_name}' for printing, '{var_name}' has not been initialised yet"))  # throw error if variable has not been defined yet
                return var_type
            elif (var_name, dep) in self.initialized_variables:
                var_type = self.initialized_variables[(var_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Variable '{var_name}' does not exist, thus cannot be used for printing"))  # throw error if variable does not exist

    def get_array(self, array_name, depth):
        """
        Get an array from its name and depth.
        :param array_name: Name of the array.
        :param depth: Depth of the node.
        """

        var_type = 'none'  # Variable type to be returned.

        for dep in range(self.depth, -1, -1):
            if (array_name, dep) in self.uninitialized_arrays:
                print_status("Uninitialized", Exception(
                    f"Cannot print values from the array '{array_name}', '{array_name}' has not been initialised yet"))  # throw error if array has not been defined yet
            elif (array_name, dep) in self.initialized_arrays:
                var_type = self.initialized_arrays[(array_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Array '{array_name}' does not exist, thus cannot be used in a print statement"))  # throw error if array does not exist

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
            if value > 2147483647 or value < -2147483648 :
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
