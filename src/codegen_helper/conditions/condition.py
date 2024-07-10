from src.codegen_helper.conditions.traverse_condition import *


def process_conditions(self, expr, label_true="IF_BODY_0", label_false="IF_END_0", depth=0, if_id=0):
    commands = []
    indent = "    " * depth

    if isinstance(expr, LogicalOperation):
        if expr.operator == '||':
            # commands.append(f"{indent} # {expr.operator}")
            next_label = f"OR_TRUE_{depth + 1}_{if_id}"
            # Nur für den rechten Teil der OR-Operation wird ein neues Label gesetzt

            commands += self.process_conditions(expr.left, label_true, next_label, depth + 1)
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}, {next_label}")
            commands.append(f"{indent}{next_label}:")  # Setze neues Label für den rechten Ausdruck

            commands += self.process_conditions(expr.right, label_true, label_false, depth + 1)
            # commands.append(f"{indent} # {expr.operator}")
        elif expr.operator == '&&':
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")
            # Keine neuen Labels zwischen AND-Verknüpfungen, da beide Bedingungen wahr sein müssen
            commands += self.process_conditions(expr.left, label_true, label_false, depth + 1)
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")
            commands += self.process_conditions(expr.right, label_true, label_false, depth + 1)
            # commands.append(f"{indent} # {expr.operator}, label_false={label_false}, label_true={label_true}")

    elif isinstance(expr, RelationalOperation):

        if isinstance(expr.left, Value) and isinstance(expr.right, Value):
            # commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            left_value_code = self.process_values(expr.left, indent, 'rax')
            right_value_code = self.process_values(expr.right, indent, 'rbx')

            # Füge die generierten Codes für linke und rechte Werte hinzu
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            commands.append(f"{indent} # left={expr.left}")
            commands.append(f"{indent} # left={expr.right}")
            commands.append([left_value_code,
                             right_value_code,
                             f"{indent} cmp rax, rbx",
                             f"{indent} {comparison_code_revers[expr.operator]}",
                             # f"{indent} {comparison_code_revers[expr.operator]} {label_false} {label_true}",
                             ])
            # commands.append(f"{indent} jmp {label_true}")
            # commands.append(f"{indent} jmp {label_false}")
        elif isinstance(expr.left, ArithmeticOperation) and isinstance(expr.right, Value):
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            commands.append(f"{indent} # left={expr.left}")

            print(expr)
            commands += self.process_conditions(expr.left, label_true, label_false, depth + 1)

            commands.append(f"{indent} # right={expr.right}")
            right_value_code = self.process_values(expr.right, indent, 'rbx')
            commands.append([right_value_code,
                             f"{indent} cmp rax, rbx",
                             f"{indent} {comparison_code_revers[expr.operator]}",
                             ])

        elif isinstance(expr.left, Value) and isinstance(expr.right, ArithmeticOperation):
            commands.append(f"\n{indent} # RelationalOperation(operator='{expr.operator}')")
            commands.append(f"{indent} # left={expr.left}")
            commands.append(f"{indent} # right={expr.right}")
            # print(expr)
            left_value_code = self.process_values(expr.left, indent, 'rbx')
            commands += self.process_conditions(expr.right, label_true, label_false, depth + 1)
            commands.append([left_value_code,
                             f"{indent} cmp rbx, rax",
                             f"{indent} {comparison_code_revers[expr.operator]}",
                             ])

            # commands += self.process_conditions(expr.right, label_true, label_false, depth + 1)

    elif isinstance(expr, ArithmeticOperation):
        evaluate_arithmetic_expr(self, expr, commands, indent, depth)

        '''
        if isinstance(expr.left, Value) and isinstance(expr.right, Value):

            commands.append(f"\n{indent} # ArithmeticOperation(operator='{expr.operator}')")
            commands.append(f"\n{indent} # ArithmeticOperation(left='{expr.left}')")
            commands.append(f"\n{indent} # ArithmeticOperation(right='{expr.right}')")

            commands.append(self.process_values(expr.left, indent, 'rax'))
            commands.append(self.process_values(expr.right, indent, 'rbx'))
            # commands += self.process_conditions(expr.left, label_true, label_false, depth + 1)
            # commands += self.process_conditions(expr.right, label_true, label_false, depth + 1)
            # Append the appropriate assembly code based on the operator

            if expr.operator == '+':
                commands.append(f"{indent}add rax, rbx  # Add right to left\n")
            elif expr.operator == '-':
                commands.append(f"{indent}sub rax, rbx  # Subtract right from left\n")
            elif expr.operator == '*':
                commands.append(f"{indent}imul rax, rbx  # Multiply left by right\n")
            elif expr.operator == '/':
                commands.append(f"{indent}cqo  # Sign-extend rax into rdx:rax for division\n")
                commands.append(f"{indent}idiv rbx  # Divide rax by rbx, result in rax, remainder in rdx\n")
            elif expr.operator == '%':
                commands.append(f"{indent}cqo  # Sign-extend rax into rdx:rax for division\n")
                commands.append(f"{indent}idiv rbx  # Divide rax by rbx\n")
                commands.append(f"{indent}mov rax, rdx  # Move remainder from rdx to rax\n")
        else:
            commands.append(f"\n{indent} #111 '{expr}')")
            commands += self.process_conditions(expr.left, label_true, label_false, depth + 1)
            commands += self.process_conditions(expr.right, label_true, label_false, depth + 1)
        '''





    elif isinstance(expr, UnaryOperation):
        if expr.operator == '!':
            print(expr.operand)
            value_code = self.process_values(expr.operand, indent, 'rax')

            commands.append(f"\n{indent} # UnaryOperation(operator='{expr.operator}', operand={expr.operand})")
            commands.append([value_code,
                             # [f"{indent} movzx rax, byte ptr [{expr.operand.variable}]",
                             f"{indent} test rax, rax",
                             # f"{indent} jz {label_false}"
                             f"{indent} jnz "
                             ])
            # commands.append(f"{indent}# Springt, wenn boolean-value True ist")
            # exit(0)

    elif isinstance(expr, Value):
        # commands.append(process_values(expr, indent, 'rax'))
        value_code = self.process_values(expr, indent, 'rax')
        commands.append(f"\n{indent} # Value(variable='{expr}')")
        commands.append([value_code,
                         # [f"{indent} movzx rax, byte ptr [{expr.variable}]",
                         f"{indent} test rax, rax ",
                         f"{indent} jz "
                         ])
        # commands.append(f"{indent}# Springt zur {label_false} wenn boolean_value falsch ist")
        # commands.append(f"{indent} jmp {label_false}\t# sonst Springe zu nächsten Or_label")
    return commands


def evaluate_arithmetic_expr(self, expr, commands: list, indent='', depth=0):
    # Start with evaluating the left-hand side expression
    commands.append(f"{indent} # left={expr.left}")

    self.evaluate_primary_condition(expr.left, commands)
    # Store left result
    commands.append(f"{indent}push rax  # Save left result on stack\n")

    # Evaluate the right-hand side expression
    commands.append(f"{indent} # right={expr.right}")
    self.evaluate_primary_condition(expr.right, commands)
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


def evaluate_primary_condition(self, primary, commands: list, indent='', depth=0):
    if isinstance(primary, Value):
        # left_value_code = self.process_values(primary, 'rax')
        commands.append(self.process_values(primary, '', 'rax'))

    elif isinstance(primary, ArithmeticOperation):
        self.evaluate_arithmetic_expr(primary, commands)
    else:
        commands += self.process_conditions(primary)  # unerwartete Ereignisse
        # Fallback für unerwartete Ausdruckstypen
        # commands.append(f"{indent}# ERROR: Unbekannter Ausdruckstyp: {primary}\n")


def process_statement_condition(self, condition, body_label, end_label, if_id):
    structured_data = traverse(condition)
    assembly_output = self.process_conditions(structured_data, label_true=body_label, label_false=end_label,
                                              if_id=if_id)
    formatted_assembly_condition = self.process_assembly_output(assembly_output, body_label, end_label)
    self.assembly_code = self.assembly_code + formatted_assembly_condition


def countList(lst):
    """
    Counts the number of lists within a list and returns the position and length of each list.
    :param lst: List containing potentially nested lists.
    :return: List of tuples where each tuple contains the index of the list within the outer list and the number of elements in the list.
    """
    result = []
    for index, item in enumerate(lst):
        if isinstance(item, list):
            label, last_label = get_next_or_label(lst, index)
            result.append((index, len(item), label, last_label))

    return result


def get_next_or_label(liste: list, start_index: int):
    or_label = ""
    is_last_block_in_or = 0
    for index, item in enumerate(liste[start_index:], start=start_index):
        if isinstance(item, list):
            is_last_block_in_or += 1
            continue
        elif (item.strip()).startswith("OR_TRUE_"):
            # print(f"Index: {index}, Wert: {(item.strip()).strip(':')}")
            if is_last_block_in_or == 1:
                or_label = (item.strip()).strip(':'), "last_block_in_or"
            else:
                or_label = (item.strip()).strip(':'), None
            break
    if or_label is "" and is_last_block_in_or == 1:
        return "no_or_label_more", "last_block"
    elif or_label is "":
        return "no_or_label_more", None
    else:
        return or_label


'''
[(5, 4, next_or_label), (10, 4, next_or_label, last_element_vor_next_or_label), (17, 4, next_or_label),
 (20, 3, next_or_label),
 (27, 4, next_or_label, last_element_vor_next_or_label),
 (33, 3, next_or_label), (39, 4, next_or_label, no_or_label_more)]
Beispiel:
[(5, 4, 'OR_TRUE_2'), (10, 4, ('OR_TRUE_2', 'last_block_in_or')),
 (17, 4, 'OR_TRUE_1'), (20, 3, 'OR_TRUE_1'), (27, 4, ('OR_TRUE_1', 'last_block_in_or')),
 (33, 3, 'no_or_label_more'), (39, 4, ('no_or_label_more', 'last_block'))]
'''


def get_and_increment_first_or_label(condition_list: list):
    # Teile den String an den Unterstrichen
    if condition_list[0][2].startswith('OR_TRUE_'):
        parts = condition_list[0][2].split('_')

        # Überprüfe, ob der String korrekt formatiert ist und genügend Teile enthält
        if len(parts) == 4 and parts[0] == "OR" and parts[2].isdigit():
            # Erhöhe die mittlere Zahl um 1
            middle_number = int(parts[2]) + 1

            # Setze den String mit der erhöhten Zahl wieder zusammen
            updated_string = f"{parts[0]}_{parts[1]}_{middle_number}_{parts[3]}"
            print(updated_string)
        else:
            print("Format des Strings ist ungültig oder unerwartet")
    # print(condition_list)


# Helper dictionaries for jump commands and comparison codes
comparison_code = {
    '==': 'je',
    '!=': 'jne',
    '<': 'jl',
    '>': 'jg',
    '<=': 'jle',
    '>=': 'jge'
}
comparison_code_revers = {
    '==': 'jne',  # Springe, wenn nicht gleich
    '!=': 'je',  # Springe, wenn gleich
    '<': 'jg',  # Springe, wenn nicht kleiner
    '>': 'jl',
    '<=': 'jge',
    '>=': 'jle'
}
commands_revers = {
    'jne': 'je',
    'je': 'jne',
    'jg': 'jl',
    'jl': 'jg',
    'jge': 'jle',
    'jle': 'jge',
    'jz': 'jnz',
    'jnz': 'jz'
}


# jnz Springe wenn das Ergebnis der Test-Operation nicht 0 True ist (rax war nicht 0)
# jz  Springe wenn das Ergebnis der Test-Operation 0 False ist  (rax war 0)


def process_assembly_output(self, assembly_condition, body_label, end_label):
    # print(countList(assembly_output))
    label_pose_list = countList(assembly_condition)
    print(label_pose_list)
    first_or_label = get_and_increment_first_or_label(label_pose_list)
    # print(first_or_label)
    for i in label_pose_list:
        # print(i[0], i[1], i[2], i[3])
        if i[2].startswith("OR_TRUE_") and i[3] is None:
            assembly_condition[i[0]][i[1] - 1] = assembly_condition[i[0]][i[1] - 1] + " " + i[2] + "\n"
        elif i[2].startswith("OR_TRUE_") and i[3] == "last_block_in_or":
            assembly_condition[i[0]][i[1] - 1] = commands_revers[
                                                     assembly_condition[i[0]][i[1] - 1].strip()] + " " + body_label
            # print(assembly_output[i[0]][i[1]-1])
        elif i[2] == "no_or_label_more" and i[3] is None:
            assembly_condition[i[0]][i[1] - 1] = assembly_condition[i[0]][i[1] - 1] + " " + end_label + "\n"
        elif i[2] == "no_or_label_more" and i[3] == "last_block":
            assembly_condition[i[0]][i[1] - 1] = commands_revers[
                                                     assembly_condition[i[0]][i[1] - 1].strip()] + " " + body_label
            assembly_condition[i[0]].append(f"jmp {end_label}")

    if first_or_label is not None:
        assembly_condition.insert(0, first_or_label)
    # else:
    #    assembly_condition.insert(0, "OR_TRUE:")

    formatted_assembly_condition = []
    # print(assembly_condition)
    for item in assembly_condition:
        # print(item)
        if isinstance(item, list):
            for line in item:
                formatted_assembly_condition.append("\t" + line.strip(' ') + "\n")
                # print(line)

        elif (item.strip()).startswith("OR_TRUE"):
            formatted_assembly_condition.append("\n" + item.strip() + "\n")
        else:
            formatted_assembly_condition.append("\t" + item.strip() + "\n")
            # print(item)
    return formatted_assembly_condition
