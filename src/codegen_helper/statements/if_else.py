

def process_simple_if_statement(self, statement):
    self.assembly_code.append('\n# Simple If Statement')
    current_if_id = self.if_statement_counter
    self.if_statement_counter += 1  # Zähler hier erhöhen

    if_body = statement.get('if_body_single_line') or statement.get('if_body_curly_braces')
    self.process_simple_if_body(if_body, current_if_id)

def process_if_else_statement(self, statement):
    self.assembly_code.append('\n# If Else Statement')
    current_if_id = self.if_statement_counter
    self.if_statement_counter += 1  # Zähler hier erhöhen

    if_body = statement.get('if_body_single_line') or statement.get('if_body_curly_braces')
    self.process_if_else_body(if_body, current_if_id, is_if_body=True)

    else_body = statement.get('else_body_single_line') or statement.get('else_body_curly_braces')
    if else_body:
        self.process_if_else_body(else_body, current_if_id, is_else_body=True)

def process_simple_if_body(self, body, if_id):
    start_label = f'if_start_{if_id}'
    body_label = f'if_body_{if_id}'
    end_label = f'if_end_{if_id}'

    self.assembly_code.append(f'\n{start_label}:\n')
    self.process_statement_condition(body['condition'], body_label, end_label, if_id)

    self.assembly_code.append(f'\n{body_label}:\n')
    # Inhalt des Blocks verarbeiten
    for content in body.get('body', []):
        self.process_statements([content])
    self.assembly_code.append(f'\n{end_label}:\n')

def process_if_else_body(self, body, if_id, is_if_body=False, is_else_body=False):
    '''
        if_start
            condition
            erfüllt: springe if_body
            nicht erfüllt: springe else_start
        if_body:
            print x
            springe else_end
        else_start
            print y
        else_end
    '''
    start_label, body_label, end_label, end_else_label = "", "", "", ""
    if is_if_body:
        start_label = f'if_start_{if_id}'
        body_label = f'if_body_{if_id}'
        end_label = f'else_start_{if_id}'
        end_else_label = f'else_end_{if_id}'
    elif is_else_body:
        start_label = f'else_start_{if_id}'
        end_label = f'else_end_{if_id}'

    self.assembly_code.append(f'\n{start_label}:\n')
    if is_if_body:
        self.process_statement_condition(body['condition'], body_label, end_label, if_id)

    if is_if_body:
        self.assembly_code.append(f'\n{body_label}:\n')
    # Inhalt des Blocks verarbeiten
    for content in body.get('body', []):
        self.process_statements([content])

    if is_if_body:
        self.assembly_code.append(f'    jmp {end_else_label}\n')
    # elif is_else_body:
    #        self.assembly_code.append(f'    jmp {end_label}')  # Springe zum Ende, um das Else zu überspringen

    if is_else_body:
        self.assembly_code.append(f'\n{end_label}:\n')
