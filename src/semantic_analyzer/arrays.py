from logger.logger import print_status


class ArrayAnalyzer:
    def __init__(self):
        """
        Initializes the array analyzer.
        """

        self.initialized_variables = {}
        self.uninitialized_variables = {}
        self.initialized_arrays = {}
        self.uninitialized_arrays = {}
        self.depth = 0

    def analyze(self, array_declaration, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Performs semantic analysis on arrays to ensure declarations and uses are valid.
        :param array_declaration: Array operation to analyze.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        print_status("Performing semantic analysis on arrays...", True)

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        self.check(array_declaration)

        print_status("Semantic analysis on arrays completed.", True)

        return [self.initialized_arrays, self.uninitialized_arrays]

    def check(self, declaration):
        """
        Check the array operation.
        :param declaration: Array declaration.
        """

        if 'array_declaration_without_initialization' in declaration and declaration['array_declaration_without_initialization'] is not None:

            array = declaration['array_declaration_without_initialization']
            array_name = array['name']  # Get the array name from the declaration.
            array_type = array['type']  # Get the array type from the declaration.
            #array_size = array['size']  # Get the array size from the declaration.
            array_size = self.check_size(array_name, array)  # Check if array size is valid.
            self.push_back_uninitialized_array(array_name, self.depth, array_type, array_size)
        elif 'array_declaration_with_initialization' in declaration and declaration['array_declaration_with_initialization'] is not None:

            array = declaration['array_declaration_with_initialization']
            array_name = array['name']  # Get the array name from the declaration.
            array_type = array['type']  # Get the array type from the declaration.
            #array_size = array['size']  # Get the array size from the declaration.
            array_size = self.check_size(array_name, array)  # Check if array size is valid.
            self.check_decl_types(array)  # Check if array declaration has correct type.
            self.push_back_initialized_array(array_name, self.depth, array_type, array_size)

    def check_size(self, array_name, array_size):
        """
        Check the array size and return it.
        :param array_name: Array name.
        :param array_size: Array size.
        """

        if 'integer_index' in array_size and array_size['integer_index'] is not None:
            size = array_size['integer_index']

            if int(size) <= 0:
                print_status("Wrong array size", Exception(f"'{array_name}' has invalid size: '{size}' "))


            return array_size['integer_index']
        elif 'variable_index' in array_size and array_size['variable_index'] is not None:
            variable = array_size['variable_index']
            variable_type = self.get_variable_type(variable, 1)

            if variable_type != 'integer':
                print_status("Size type", Exception(f"'{array_name}' has wrong type of size: '{variable}' is type '{variable_type}' and not 'integer' "))

            return array_size['variable_index']

    def check_index(self, array_name, array_index):
        """
        Check the array index.
        :param array_name: Array name.
        :param array_size: Array size.
        """

        if 'integer_index' in array_index and array_index['integer_index'] is not None:
            size = array_index['integer_index']

            if int(size) < 0:
                print_status("Wrong array size", Exception(f"'{array_name}' has invalid size: '{size}' "))
        elif 'variable_index' in array_index and array_index['variable_index'] is not None:
            variable = array_index['variable_index']
            variable_type = self.get_variable_type(variable, 1)

            if variable_type != 'integer':
                print_status("Size type", Exception(f"'{array_name}' has wrong type of index: '{variable}' is type '{variable_type}' and not 'integer' "))

    def push_back_initialized_array(self, array_name, dep, array_type, array_size):
        """
        Push back initialised Array into Array list.
        :param array_name: Array name.
        :param dep: Depth of the variable.
        :param array_type: Array type.
        :param array_size: Array size.
        """

        if (array_name, dep) in self.initialized_arrays:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Array redefinition", Exception(f"Array '{array_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.initialized_arrays[(array_name, dep)] = (array_type, array_size)

    def push_back_uninitialized_array(self, array_name, dep, array_type, array_size):
        """
        Push back initialised Array into Array list.
        :param array_name: Array name.
        :param dep: Depth of the variable.
        :param array_type: Array type.
        :param array_size: Array size.
        """

        if (array_name, dep) in self.uninitialized_arrays:
            # Check if the variable has already been defined, which is not allowed.
            print_status("Array redefinition", Exception(f"Array '{array_name}' is redefined."))
        # Add the variable to the dictionary of defined variables.
        self.uninitialized_arrays[(array_name, dep)] = (array_type, array_size)

    def check_decl_types(self, array):
        """
        Checks types in the AST node.
        :param array: The array to check.
        """

        array_size = 0
        init_size = 0  # Tracking the size of the init values

        array_name = array['name']  # Get the array name from the declaration.
        array_type = array['type']  # Get the array type from the declaration.
        #array_size_tuple = array['size']  # Get the array size from the declaration.

        if 'integer_index' in array and array['integer_index'] is not None:
            array_size = array['integer_index']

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
            if isinstance(value, int):
                if value > 2147483647 or value < -2147483648:
                    print_status("Int size", Exception(
                        f"Invalid integer size: '{value}' "))  # throw error if int is too big or too small do not match
            elif isinstance(value, str):
                if int(value) > 2147483647 or int(value) < -2147483648:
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

    def remove_unscoped_arrays(self, initialized_arrays, uninitialized_arrays, depth):
        """
        Pops none global arrays, after a scope is closed.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        if self.initialized_arrays:
            self.initialized_arrays = {key: value for key, value in self.initialized_arrays.items() if key[1] <= depth - 1}
        if self.uninitialized_arrays:
            self.uninitialized_arrays = {key: value for key, value in self.uninitialized_arrays.items() if key[1] <= depth - 1}

        return [self.initialized_arrays, self.uninitialized_arrays]

    def check_array_assign(self, assignment, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Check array assignment to a single value
        :param assignment: Assignment to check.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        self.check_array_assign_index(assignment)  # Check if index is valid

        array_name = assignment['array']
        array = self.get_array(array_name,self.depth)

        assignment_variable_type = {}
        array_type = array[0]

        assign_value = assignment['value']

        if 'variable' in assign_value and assign_value['variable'] is not None:
            assignment_variable = assign_value['variable']
            assignment_variable_type = self.get_variable_type(assignment_variable, 1)

            if array_type != assignment_variable_type:
                print_status("Assign type", Exception(
                    f"'{array_name}' has wrong type of assignment value: '{assignment_variable}' is type '{assignment_variable_type}' and not '{array_type}' "))
        else:
            [assignment_variable_value, assignment_variable_type] = self.get_value_and_type(assign_value)
            if array_type != assignment_variable_type:
                print_status("Assign type", Exception(
                    f"'{array_name}' has wrong type of assignment value: '{assignment_variable_value}' is type '{assignment_variable_type}' and not '{array_type}' "))

        return [self.initialized_arrays, self.uninitialized_arrays]

    def check_array_arithmetic_assign(self, assignment, initialized_variables, uninitialized_variables, initialized_arrays, uninitialized_arrays, depth=0):
        """
        Check array assignment to an arithmetic expression
        :param assignment: Assignment to check.
        :param initialized_variables: Initialized variables to be used in assignments.
        :param uninitialized_variables: Uninitialized variables to be assigned in assignments.
        :param initialized_arrays: Initialized arrays to be used in printing.
        :param uninitialized_arrays: Uninitialized arrays to be assigned in printing.
        :param depth: Depth of the node.
        """

        self.initialized_variables = initialized_variables
        self.uninitialized_variables = uninitialized_variables
        self.initialized_arrays = initialized_arrays
        self.uninitialized_arrays = uninitialized_arrays
        self.depth = depth

        self.check_array_assign_index(assignment)  # Check if index is valid

        array_name = assignment['array']
        expression = assignment['expression']

        values = self.extract_values(expression)  # Get the arithmetic values and variables.

        for value in values:
            if 'variable' in value and value['variable'] is not None:  # Check the variables
                self.check_arithmetic_variable_assignment_types(array_name, value)  # Check if variable assignment has correct type.
            elif 'array' in value and value['array'] is not None:  # Check the variables
                self.check_arithmetic_array_assignment_types(array_name, value)  # Check if variable assignment has correct type.
            else:  # Check the values
                self.check_arithmetic_value_assignment_types(array_name, value)  # Check if value assignment has correct type.

        return [self.initialized_arrays, self.uninitialized_arrays]

    def extract_values(self, node):
        """
        Get all the values from an arithmetic assignment
        :param node: The AST node to check.
        """
        values = []

        def recursive_extract(d):
            if isinstance(d, dict):
                for key, value in d.items():
                    if key == 'value':
                        values.append(value)
                    recursive_extract(value)
            elif isinstance(d, list):
                for item in d:
                    recursive_extract(item)

        recursive_extract(node)
        return values

    def check_arithmetic_value_assignment_types(self, array_name, assign_val):
        """
        Checks value assignment of a variable.
        :param array_name: The array name to check type against.
        :param assign_val: The value to check its type.
        """

        array = self.get_array(array_name,self.depth)
        array_type = array[0]

        [new_value, new_value_type] = self.get_value_and_type(assign_val)  # Get the new value and its type to be checked.

        if new_value_type != array_type:
            print_status("Assign type", Exception(
                f"'Array {array_name}' has wrong type of assignment: '{new_value}' is not '{array_type}' "))  # throw error if types do not match

    def check_arithmetic_array_assignment_types (self, array_name, assign_arr):
        """
        Checks variable assignment of a variable.
        :param array_name: The array name to check type against.
        :param assign_arr: The array to check its type.
        """

        array = self.get_array(array_name, self.depth)
        array_type = array[0]

        assign_array_name = assign_arr['array']  # Get the variable name of the assigned variable.
        assign_array = self.get_array(assign_array_name, self.depth)
        assign_array_type = assign_array[0]

        self.check_index(assign_array_name, assign_arr)

        if assign_array_type != array_type:
            print_status("Assign var type", Exception(
                f"'Array {array_name}' has wrong type of assignment : Assigned array '{assign_array_name}' is not '{array_type}', it is '{assign_array_type}' "))  # throw error if types do not match

    def check_arithmetic_variable_assignment_types(self, array_name, assign_var):
        """
        Checks array assignment of an array.
        :param array_name: The array name to check type against.
        :param assign_var: The variable to check its type.
        """

        array = self.get_array(array_name, self.depth)
        array_type = array[0]

        new_var_name = assign_var['variable']  # Get the variable name of the assigned variable.
        new_var_type = self.get_variable_type(new_var_name, 1)

        if new_var_type != array_type:
            print_status("Assign var type", Exception(
                f"'Array {array_name}' has wrong type of assignment : '{new_var_name}' is not '{array_type}', it is '{new_var_type}' "))  # throw error if types do not match


    def check_array_assign_index(self, assignment):
        """
        Check array assignment index validity.
        :param assignment: Assignment to check.
        """

        array_name = assignment['array']
        array = self.get_array(array_name,self.depth)

        if 'variable_index' in assignment and assignment['variable_index'] is not None:
            assignment_variable = assignment['variable_index']
            assignment_variable_type = self.get_variable_type(assignment_variable, 1)

            if assignment_variable_type != 'integer':
                print_status("Array assignment index", Exception(
                    f"Assignment of index for array '{array_name}' is invalid: '{assignment_variable}' is type  '{assignment_variable_type}' "))

        elif 'integer_index' in assignment and assignment['integer_index'] is not None:
            assignment_index = assignment['integer_index']
            array_size = array[1]

            if isinstance(array_size, dict) and 'integer_index' in array_size and array_size['integer_index'] is not None:
                array_int_size = array_size['integer_index']
                if assignment_index < 0 or assignment_index > array_int_size:
                    print_status("Array assignment index", Exception(
                        f"Assignment of index '{assignment_index}' is invalid: Array '{array_name}' only has size of '{array_int_size}' "))

    def get_array(self, array_name, depth):
        """
        Get an array from its name and depth.
        :param array_name: Name of the array.
        :param depth: Depth of the node.
        """

        var_type = 'none'  # Variable type to be returned.

        for dep in range(self.depth, -1, -1):
            if (array_name, dep) in self.uninitialized_arrays:
                var_type = self.uninitialized_arrays[(array_name, dep)]
                return var_type
            elif (array_name, dep) in self.initialized_arrays:
                var_type = self.initialized_arrays[(array_name, dep)]
                return var_type

        print_status("Undefined", Exception(f"Array '{array_name}' does not exist, thus cannot be used to assign a value to"))  # throw error if array does not exist

