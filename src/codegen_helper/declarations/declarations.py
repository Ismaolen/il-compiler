



def declare_variables(self):
    self.assembly_code.append('\n\n.section .data\n\n')
    self.assembly_code.append('\tbuffer: .asciz "%d"\n')
    self.assembly_code.append('\tstr_buffer: .asciz "%s"\n')

    if self.asciz_variables: self.asciz_variables[0] = '\n\n\t# .Asciz Variables\n\t' + self.asciz_variables[0]
    self.assembly_code.append('\n\t'.join(self.asciz_variables))

    if self.quad_variables: self.quad_variables[0] = '\n\n\t# .Quad Variables\n\t' + self.quad_variables[0]
    self.assembly_code.append('\n\t'.join(self.quad_variables))

    if self.byte_variables: self.byte_variables[0] = '\n\n\t# .Byte Variables\n\t' + self.byte_variables[0]
    self.assembly_code.append('\n\t'.join(self.byte_variables))

    if self.space_variables: self.space_variables[0] = '\n\t# .Space Variables\n\t' + self.space_variables[0]
    self.assembly_code.append('\n\t'.join(self.space_variables))


def process_single_value_declaration(self, decl):
    name = decl['name']
    value = decl['value']
    if decl['type'] == 'integer' and 'int_value' in value:
        self.quad_variables.append(f'{name}: .quad {value["int_value"]}')
    elif decl['type'] == 'integer' and 'variable' in value:
        self.quad_variables.append(f'{name}: .quad 0')
        self.assembly_code.append(f'    mov r12, [{value["variable"]}]\n')
        self.assembly_code.append(f'    mov [{name}], r12\n')
    # TODO: Handle declaration with a variable assignment
    elif decl['type'] == 'string' and 'str_value' in value:
        self.asciz_variables.append(f'{name}: .asciz "{value["str_value"]}"')
    elif decl['type'] == 'char' and 'char_value' in value:
        # Extrahiere den Buchstaben aus den einfachen Anführungszeichen
        char = value["char_value"].strip("'")
        # Erstelle die Assembler-Direktive mit doppelten Anführungszeichen und Null-Terminator
        self.asciz_variables.append(
            f'{name}: .asciz "{char}"\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
        # self.variables.append(f'{name}: .asciz {value["char_value"]}\t\t# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String')
    elif decl['type'] == 'boolean' and 'boolean_value' in value:
        self.byte_variables.append(f'{name}: .byte {1 if value["boolean_value"] == "true" else 0}')

def process_variable_declaration_with_arithmetic_operations(self, declaration):
    name = declaration['name']
    type = declaration['type']
    self.quad_variables.append(f'{name}: .quad 0')  # Reserviere Speicherplatz für die Variable
    expression = declaration['expression']

    # Generiere Code für die Berechnung des Ausdrucks

    # self.call_function_in__start.append(f'{name}_calc')
    # self.handel_function_calls(f'{name}_calc')
    self.assembly_code.append('\n#Berechnung des Ausdrucks\n')
    self.assembly_code.append(f'{name}_calc:\n')
    self.evaluate_expression(expression)
    if type == 'integer':
        self.assembly_code.append(f'    mov [{name}], rax\n')
    # self.assembly_code.append('    ret')

def process_variable_declaration_without_initialization(self, decl):
    name = decl['name']
    if decl['type'] == 'integer':
        self.quad_variables.append(f'{name}: .quad 0')
    elif decl['type'] == 'char' or decl['type'] == 'string':
        self.asciz_variables.append(f'{name}: .asciz ""')
    elif decl['type'] == 'boolean':
        self.byte_variables.append(f'{name}: .byte 0')



def process_array_declaration(self, decl):
    name = decl['name']
    values = decl['values']

    if decl['type'] == 'integer':
        unique_variables = []
        for index, value in enumerate(values):
            if 'int_value' in value:
                var_name = f"value{name}_{index + 1}"
                self.quad_variables.append(f"{var_name}: .quad {value['int_value']}")
                unique_variables.append(var_name)
            elif 'variable' in value:
                unique_variables.append(value['variable'])
        self.quad_variables.append(f"# .integer_array\n\t{name}: .quad " + ', '.join(unique_variables))
    #    self.quad_variables.append(
    #        f'# .integer_array\n\t{name}: .quad ' + ', '.join(
    #            str(v['int_value']) if 'int_value' in v else str(v['variable']) for v in values
    #        ))
    elif decl['type'] == 'string':
        # Erstellt Einzelzeilen für jeden String und sammelt die Labels für das Pointer-Array
        # """
        labels = []
        for i, value in enumerate(values):
            string_label = f"{name}_{i}"
            self.asciz_variables.append(f"{string_label}: .asciz \"{value['str_value']}\"")
            labels.append(string_label)
        # Erstellt das Array von Zeigern auf die Strings
        self.quad_variables.append(f'# .string_array\n\t{name}: .quad ' + ', '.join(labels))
        # """
        # self.variables.append(f'{name}: .asciz ' + ', '.join(f'"{v["str_value"]}"' for v in values))

    elif decl['type'] == 'boolean':
        self.byte_variables.append(f'# .boolean_array\n\t{name}: .byte ' + ', '.join
        (str(1 if v['boolean_value'] == 'true' else 0) for v in values))

def process_array_declaration_without_initialization(self, decl):
    name = decl['name']
    print(decl)
    if decl['type'] == 'integer':
        print(decl)
        if "integer_index" in decl:
            self.space_variables.append(f'# .integer_space_array\n\t{name}: .space {decl["integer_index"] * 8}'
                                        f'\t# Reserviere Speicherplatz für {decl["integer_index"]} 8-Byte-Elemente')
        elif "variable_index" in decl: #TODO not work now
            # feld_eratosthenes: array [grenze_eratosthenes] integer; # Not work now:
            # Error: .space, .nops or .fill specifies non-absolute value
            # Verwendung von: extern malloc, free  ; Externe Funktionen zur Speicherallokation und -freigabe
            self.space_variables.append(f'# .integer_space_array\n\t{name}: .space {decl["variable_index"]} * 8')
    elif decl['type'] == 'boolean':
        self.space_variables.append(f'# .boolean_space_array\n\t{name}: .space {decl["integer_index"]}')
    elif decl['type'] == 'char':
        self.space_variables.append(f'{name}: .space {decl["integer_index"]}')
    elif decl['type'] == 'string':
        self.space_variables.append(f'# .string_space_array\n\t{name}: .space {decl["integer_index"] * 4}')




def handel_declaration_extern_functions(self, extern_ast):
    function_name = extern_ast['function_name']
    self.extern_functions.append(f'.extern {function_name}\n')


def variable_declaration_with_function_call(self, decl):
    variabelen_name = decl['name']


    type = decl['type']
    self.quad_variables.append(f'{variabelen_name}: .quad 0')  # Reserviere Speicherplatz für die Variable
    function_name = decl['function_name']

    self.assembly_code.append(f'\n\tcall {function_name}\n')
    self.assembly_code.append(f'\tmov [{variabelen_name}], rax\n')


    pass