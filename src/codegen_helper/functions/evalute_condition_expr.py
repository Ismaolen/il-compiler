from src.codegen_helper.conditions.traverse_condition import Value, ArithmeticOperation


def evaluate_arithmetic_expr_f(self, variable_offsets, expr, commands: list, indent='', depth=0):
    # Start with evaluating the left-hand side expression
    commands.append(f"{indent} # left={expr.left}")

    self.evaluate_primary_condition_f(variable_offsets, expr.left, commands)
    # Store left result
    commands.append(f"{indent}push rax  # Save left result on stack\n")

    # Evaluate the right-hand side expression
    commands.append(f"{indent} # right={expr.right}")
    self.evaluate_primary_condition_f(variable_offsets, expr.right, commands)
    # Move right result into another register
    commands.append(f"{indent}mov rbx, rax  # Move right result into rbx\n")

    # Restore left result from stack into rax
    commands.append(f"{indent}pop rax  # Restore left result into rax\n")

    # Append the appropriate assembly code based on the operator
    if expr.operator == '+':
        commands.append(f"\n{indent} # (operator='{expr.operator}')")
        commands.append(f"{indent}add rax, rbx  # Add right to left\n")
    elif expr.operator == '-':
        commands.append(f"\n{indent} # (operator='{expr.operator}')")
        commands.append(f"{indent}sub rax, rbx  # Subtract right from left\n")
    elif expr.operator == '*':
        commands.append(f"\n{indent} # (operator='{expr.operator}')")
        commands.append(f"{indent}imul rax, rbx  # Multiply left by right\n")
    elif expr.operator == '/':
        commands.append(f"\n{indent} # (operator='{expr.operator}')")
        commands.append(f"{indent}cqo  # Sign-extend rax into rdx:rax for division\n")
        commands.append(f"{indent}idiv rbx  # Divide rax by rbx, result in rax, remainder in rdx\n")
    elif expr.operator == '%':
        commands.append(f"\n{indent} # (operator='{expr.operator}')")
        commands.append(f"{indent}cqo  # Sign-extend rax into rdx:rax for division\n")
        commands.append(f"{indent}idiv rbx  # Divide rax by rbx\n")
        commands.append(f"{indent}mov rax, rdx  # Move remainder from rdx to rax\n")

def evaluate_primary_condition_f(self, variable_offsets, primary, commands: list, indent='', depth=0):
    if isinstance(primary, Value):
        # left_value_code = self.process_values(primary, 'rax')
        commands.append(self.process_values_f(primary, '',  'rax', variable_offsets))

    elif isinstance(primary, ArithmeticOperation):
        self.evaluate_arithmetic_expr_f(variable_offsets, primary, commands)
    else:
        commands += self.process_conditions_f(variable_offsets, primary) # unerwartete Ereignisse
        # Fallback für unerwartete Ausdruckstypen
        # commands.append(f"{indent}# ERROR: Unbekannter Ausdruckstyp: {primary}\n")



