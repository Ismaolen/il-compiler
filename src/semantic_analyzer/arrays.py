from logger.logger import print_status


class ArrayAnalyzer:
    def __init__(self):
        """
        Initializes the array analyzer.
        """

        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.depth = 0

    def analyze(self, array_declaration, initialized_variables, uninitialized_variables, depth=0):
        """
        Performs semantic analysis on arrays to ensure declarations and uses are valid.
        :param array_declaration: Array operation to analyze.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on arrays...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.depth = depth

        self.check(array_declaration)

        print_status("Semantic analysis on arrays completed.", True)

    def check(self, declaration):
        """
        Check the array operation.
        :param declaration: Array declaration.
        """

        if ('array_declaration_without_initialization' in declaration and
                declaration['array_declaration_without_initialization'] is not None):

            array = declaration['array_declaration_without_initialization']
            array_name = array['name']  # Get the array name from the declaration.
            array_type = array['type']  # Get the array type from the declaration.
            array_size = array['size']  # Get the array size from the declaration.
            self.check_size(array_name, array_type, array_size)  # Check if array size is valid.
            self.push_back_uninitialized_array(array_name, self.depth, array_type, array_size)
        elif ('array_declaration_with_initialization' in declaration and
              declaration['array_declaration_with_initialization'] is not None):

            array = declaration['array_declaration_with_initialization']
            array_name = array['name']  # Get the array name from the declaration.
            array_type = array['type']  # Get the array type from the declaration.
            array_size = array['size']  # Get the array size from the declaration.
            self.check_size(array_name, array_type, array_size)  # Check if array size is valid.
            self.check_decl_types(array)  # Check if array declaration has correct type.
            self.push_back_initialized_array(array_name, self.depth, array_type, array_size)

    def check_size(self, array_name, array_type, array_size):
        """
        Check the array operation.
        :param array_name: Array name.
        :param array_type: Array type.
        :param array_size: Array size.
        """

        if ('integer_size' in array_size and array_size['integer_size'] is not None):
            size = array_size['integer_size']

            if size <= 0:
                print_status("Wrong array size", Exception(f"'{array_name}' has invalid size: '{size}' "))
        elif ('variable_size' in array_size and array_size['variable_size'] is not None):
            variable = array_size['variable_size']
            variable_type = self.get_variable_type(variable, 1)

            if variable_type != array_type:
                print_status("Size type", Exception(f"'{array_name}' has wrong type of size: '{variable}' is type '{variable_type}' and not '{array_type}' "))

    def push_back_initialized_array(self, array_name, dep, array_type, array_size):
        """
        Push back initialised Array into Array list.
        :param array_name: Array name.
        :param dep: Depth of the variable.
        :param array_type: Array type.
        :param array_size: Array size.
        """

        if (ArrayAnalyzer, dep) in ArrayAnalyzer.initialized_arrays:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Array redefinition", Exception(f"Array '{array_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        ArrayAnalyzer.initialized_arrays[(array_name, dep)] = (array_type, array_size)

    def push_back_uninitialized_array(self, array_name, dep, array_type, array_size):
        """
        Push back initialised Array into Array list.
        :param array_name: Array name.
        :param dep: Depth of the variable.
        :param array_type: Array type.
        :param array_size: Array size.
        """

        if (array_name, dep) in ArrayAnalyzer.uninitialized_arrays:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Array redefinition", Exception(f"Array '{array_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        ArrayAnalyzer.uninitialized_arrays[(array_name, dep)] = (array_type, array_size)

    def check_decl_types(self, array):
        """
        Checks types in the AST node.
        :param array: The array to check.
        """

        array_size = 0
        init_size = 0  # Tracking the size of the init values

        array_name = array['name']  # Get the array name from the declaration.
        array_type = array['type']  # Get the array type from the declaration.
        array_size_tuple = array['size']  # Get the array size from the declaration.
        if ('integer_size' in array_size_tuple and array_size_tuple['integer_size'] is not None):
            array_size = array_size_tuple['integer_size']

        for value in array['values']:
            init_value = {}
            init_value_type = {}

            if 'variable' in value and value['variable'] is not None:
                init_value_type = self.get_variable_type(value["variable"], 1)  # Get the value and its type to be checked for every value.
                init_value = value["variable"]
            else:
                [init_value, init_value_type] = self.get_value_and_type(value)  # Get the value and its type to be checked for every value.

            if init_value_type != array_type:
                print_status("Decl type", Exception(f"'{array_name}' has wrong type of declaration value: '{init_value}' is type '{init_value_type}' and not '{array_type}' "))

            if array_size != 0:
                init_size = init_size + 1

        if array_size != init_size:
            print_status("Init size", Exception(
                f"'{array_name}' has wrong amount of initialization values: '{init_size}' are defined, but '{array_size}' are expected "))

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
                        f"Cannot assign '{var_name}' to an array value, '{var_name}' has not been initialised yet"))  # throw error if variable has not been defined yet
                return var_type
            elif (var_name, dep) in self.initialized_variables:
                var_type = self.initialized_variables[(var_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Variable '{var_name}' does not exist, thus cannot be used as an array value"))  # throw error if variable does not exist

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

    def remove_unscoped_arrays(self, depth):
        """
        Pops none global arrays, after a scope is closed.
        :param depth: Depth of the node.
        """

        if ArrayAnalyzer.initialized_arrays:
            ArrayAnalyzer.initialized_arrays = {key: value for key, value in ArrayAnalyzer.initialized_arrays.items() if key[1] <= depth - 1}
        if ArrayAnalyzer.uninitialized_arrays:
            ArrayAnalyzer.uninitialized_arrays = {key: value for key, value in ArrayAnalyzer.uninitialized_arrays.items() if key[1] <= depth - 1}


ArrayAnalyzer.initialized_arrays = {}
ArrayAnalyzer.uninitialized_arrays = {}
