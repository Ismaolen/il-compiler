from src.codegen_helper.functions.offset import get_var_offset


def evaluate_expression_f(expr, variable_offsets: dict, expression_code=None):
    # Verarbeitung des linken Teils des Ausdrucks
    expression_code = []
    evaluate_mul_expr_f(expr['left'], variable_offsets, expression_code)

    # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Operatoren
    if 'ops' in expr and 'rights' in expr:
        for op, right in zip(expr['ops'], expr['rights']):
            expression_code.append('    push rax\n')  # Sichert rax auf dem Stack
            evaluate_mul_expr_f(right, variable_offsets, expression_code)
            expression_code.append('    mov rcx, rax\n')  # Speichert das Ergebnis von right in rcx
            expression_code.append('    pop rax\n')  # Stellt den ursprünglichen rax-Wert wieder her
            if op == '+':
                expression_code.append('    add rax, rcx\n')
            elif op == '-':
                expression_code.append('    sub rax, rcx\n')
    return expression_code


def evaluate_mul_expr_f(expr, variable_offsets: dict, expression_code: list):
    # Verarbeitung des linken Primärs
    evaluate_primary_f(expr['left'], variable_offsets, expression_code)
    # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Multiplikationsoperatoren
    if 'ops' in expr and 'rights' in expr:
        for op, right in zip(expr['ops'], expr['rights']):
            expression_code.append('    push rax\n')  # Sichert eax auf dem Stack
            evaluate_primary_f(right, variable_offsets, expression_code)
            expression_code.append('    mov rbx, rax\n')  # Speichert das Ergebnis von right in ebx
            expression_code.append('    pop rax\n')  # Stellt den ursprünglichen eax-Wert wieder her
            if op == '*':
                expression_code.append('    imul rax, rbx\n')
            elif op == '/':
                expression_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                expression_code.append('    idiv rbx\n')  # Dividiert rdx:rax durch rbx, Ergebnis in rax, Rest in rdx
                # idiv  ecx             ; ebx = 1234/17     EDX = 1234%17
            elif op == '%':
                # Bereite für die Modulo-Operation vor: wie bei Division, aber interessiert nur der Rest
                expression_code.append('    cqo\n')  # Convert QuadworQWORDd to Octoword (64-bit Version von cdq)
                expression_code.append('    idiv rbx\n')  # Dividiert rdx:rax durch rbx
                expression_code.append('    mov rax, rdx\n')  # Bewege den Rest (rdx) zurück nach rax


def evaluate_primary_f(primary, variable_offsets: dict, expression_code: list):
    if 'value' in primary:
        value = primary['value']
        if 'int_value' in value:
            expression_code.append(f'    mov rax, {value["int_value"]}\n')
        elif 'variable' in value:
            var_name = value['variable']
            offset = get_var_offset(variable_offsets, var_name)
            expression_code.append(f'    mov rax, QWORD PTR [rbp-{offset}]\n')
        elif 'array' in value:
            if "index" in value and str(value["index"]).isdigit():
                expression_code.append(f'    mov rdx, [{value["array"]} + {value["index"]} * 8]\n')
                expression_code.append(f'    mov rax, [rdx]\n')
            else:
                expression_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                expression_code.append(f'    mov r11, [{value["array"]} + rdx * 8]\n')
                expression_code.append(f'    mov rax, [r11]\n')
    elif 'expression' in primary:
        evaluate_expression_f(primary['expression'], variable_offsets, expression_code)

