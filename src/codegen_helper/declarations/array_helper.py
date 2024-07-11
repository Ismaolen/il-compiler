
def get_array_type(self, variable_name):  # TODO to handel specific types of variables

    # Durchsuchen Sie alle Einträge in self.variables
    self.variables = self.asciz_variables + self.byte_variables + self.quad_variables + self.space_variables
    for variable in self.variables:
        # Reinige den Eintrag von zusätzlichen Leerzeichen und teile ihn in Zeilen
        lines = variable.strip().split('\n')
        for line in lines:
            if variable_name in line:
                # Suche in den vorherigen Zeilen nach dem Typ-Tag
                tag_index = lines.index(line) - 1
                if tag_index >= 0 and '# .string_array' in lines[tag_index]:
                    return '.string_array'
                elif tag_index >= 0 and '# .integer_array' in lines[tag_index]:
                    return '.integer_array'
                elif tag_index >= 0 and '# .boolean_array' in lines[tag_index]:
                    return '.boolean_array'
                elif tag_index >= 0 and '# .integer_space_array' in lines[tag_index]:
                    return '.integer_space_array'
    raise ValueError(f"Variable '{variable_name}' not found or has no specified array type.")

def get_variable_type(self, variable_name):
    self.variables = self.asciz_variables + self.byte_variables + self.quad_variables + self.space_variables
    index = self.find_variable_index(variable_name)  # Index der Variablen finden
    variable_entry = self.variables[index]
    # Typ und Werte extrahieren (alles nach dem Doppelpunkt)
    type_and_values = variable_entry.split(': ')[1]
    # Nur den Typ extrahieren (erstes Wort nach dem Doppelpunkt)
    variable_type = type_and_values.split(' ')[0]
    return variable_type

def find_variable_index(self, variable_name):
    self.variables = self.asciz_variables + self.byte_variables + self.quad_variables + self.space_variables
    for index, variable in enumerate(self.variables):
        # Extrahiere den Variablennamen vor dem Doppelpunkt
        name = variable.split(': ')[0]
        # print(f"Checking: {name} against {variable_name}")  # Debug-Ausgabe
        if name == variable_name:
            return index
    raise ValueError(f"'{variable_name}' is not in list")