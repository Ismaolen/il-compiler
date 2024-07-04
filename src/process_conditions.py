from typing import Counter

ast = {
    "condition": {
        "left": [
            {
                "left": [
                    {
                        "left": [
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "value": {
                                                            "variable": "x"
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ]
                            },
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "value": {
                                                            "int_value": 5
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ]
                            }
                        ],
                        "operator": [
                            "=="
                        ]
                    },
                    {
                        "left": [
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "value": {
                                                            "variable": "y"
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ]
                            },
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "value": {
                                                            "int_value": 5
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ]
                            }
                        ],
                        "operator": [
                            "!="
                        ]
                    },
                    {
                        "left": [
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "condition": {
                                                            "left": [
                                                                {
                                                                    "left": [
                                                                        {
                                                                            "left": [
                                                                                {
                                                                                    "left": [
                                                                                        {
                                                                                            "left": [
                                                                                                {
                                                                                                    "left": [
                                                                                                        {
                                                                                                            "value": {
                                                                                                                "variable": "boolean_value"
                                                                                                            }
                                                                                                        }
                                                                                                    ]
                                                                                                }
                                                                                            ]
                                                                                        }
                                                                                    ]
                                                                                },
                                                                                {
                                                                                    "left": [
                                                                                        {
                                                                                            "left": [
                                                                                                {
                                                                                                    "left": [
                                                                                                        {
                                                                                                            "value": {
                                                                                                                "boolean_value": "true"
                                                                                                            }
                                                                                                        }
                                                                                                    ]
                                                                                                }
                                                                                            ]
                                                                                        }
                                                                                    ]
                                                                                }
                                                                            ],
                                                                            "operator": [
                                                                                "=="
                                                                            ]
                                                                        }
                                                                    ]
                                                                }
                                                            ]
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ]
                            }
                        ]
                    },
                    {
                        "left": [
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "value": {
                                                            "array": "a_1_to_5",
                                                            "index": 2
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    },
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "value": {
                                                            "int_value": 2
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ],
                                "operator": [
                                    ">"
                                ]
                            }
                        ]
                    }
                ],
                "operator": [
                    "&&",
                    "&&",
                    "&&"
                ]
            },
            {
                "left": [
                    {
                        "left": [
                            {
                                "left": [
                                    {
                                        "left": [
                                            {
                                                "left": [
                                                    {
                                                        "condition": {
                                                            "left": [
                                                                {
                                                                    "left": [
                                                                        {
                                                                            "left": [
                                                                                {
                                                                                    "left": [
                                                                                        {
                                                                                            "left": [
                                                                                                {
                                                                                                    "left": [
                                                                                                        {
                                                                                                            "value": {
                                                                                                                "variable": "boolean_value"
                                                                                                            }
                                                                                                        }
                                                                                                    ]
                                                                                                }
                                                                                            ]
                                                                                        }
                                                                                    ]
                                                                                },
                                                                                {
                                                                                    "left": [
                                                                                        {
                                                                                            "left": [
                                                                                                {
                                                                                                    "left": [
                                                                                                        {
                                                                                                            "value": {
                                                                                                                "boolean_value": "true"
                                                                                                            }
                                                                                                        }
                                                                                                    ]
                                                                                                }
                                                                                            ]
                                                                                        }
                                                                                    ]
                                                                                }
                                                                            ],
                                                                            "operator": [
                                                                                "!="
                                                                            ]
                                                                        }
                                                                    ]
                                                                }
                                                            ]
                                                        }
                                                    }
                                                ]
                                            }
                                        ]
                                    }
                                ]
                            }
                        ]
                    }
                ]
            }
        ],
        "operator": [
            "||"
        ]
    }
}

from dataclasses import dataclass


@dataclass
class Value:
    variable: str = None
    int_value: int = None
    boolean_value: bool = None
    char_value: str = None
    str_value: str = None
    array_name: str = None
    array_index: int = None

    def __repr__(self):
        attrs = []
        if self.variable is not None:
            attrs.append(f"variable='{self.variable}'")
        if self.int_value is not None:
            attrs.append(f"int_value={self.int_value}")
        if self.boolean_value is not None:
            attrs.append(f"boolean_value={self.boolean_value}")
        if self.char_value is not None:
            attrs.append(f"char_value='{self.char_value}'")
        if self.str_value is not None:
            attrs.append(f"str_value='{self.str_value}'")
        if self.array_name is not None:
            # index_part = f"{self.array_index}" if self.array_index is not None else ""
            attrs.append(f"array='{self.array_name}', array_index={self.array_index}")
        return f"Value({', '.join(attrs)})"


@dataclass
class BinaryOperation:
    left: any
    operator: str
    right: any


@dataclass
class LogicalOperation:
    left: any
    operator: str
    right: any


@dataclass
class UnaryOperation:
    operator: str
    operand: any


@dataclass
class ArithmeticOperation:
    left: any
    operator: str
    right: any


@dataclass
class RelationalOperation:
    left: any
    operator: str
    right: any


def traverse(node):
    if 'condition' in node:
        expression = traverse(node['condition'])
        # Handhabung von 'logical' Operatoren auf der aktuellen Ebene, nachdem der Unterbaum verarbeitet wurde
        if 'logical' in node:
            # TODO Case !boolean is not supported for now
            return UnaryOperation(operator=node['logical'], operand=expression)
        return expression
    if 'value' in node:
        value_info = node['value']
        if 'array' in value_info:
            return Value(array_name=value_info['array'], array_index=value_info.get('index'))
        else:
            # Properly unpack with the correct keys
            return Value(**{k: v for k, v in value_info.items() if v is not None})

    left_expressions = []
    if 'left' in node:
        for child in node['left']:
            result = traverse(child)
            if result:
                left_expressions.append(result)

    if 'operator' in node and left_expressions:
        result_expression = left_expressions[0]
        for i in range(1, len(left_expressions)):
            current_operator = node['operator'][i - 1]
            if current_operator in ['&&', '||']:
                result_expression = LogicalOperation(
                    left=result_expression,
                    operator=current_operator,
                    right=left_expressions[i]
                )
            elif current_operator in ['==', '!=', '<', '<=', '>', '>=']:
                result_expression = RelationalOperation(
                    left=result_expression,
                    operator=current_operator,
                    right=left_expressions[i]
                )
            elif current_operator in ['+', '-', '*', '/', '%']:
                result_expression = ArithmeticOperation(
                    left=result_expression,
                    operator=current_operator,
                    right=left_expressions[i]
                )
        return result_expression
    elif left_expressions:
        return left_expressions[0]  # If there's only one expression, return it directly.

    return None  # Return None if there's no relevant structure found.


# Beispiel zur Nutzung der verbesserten Funktion
# structured_data = traverse(ast)
# print(structured_data)

boolean_value = {
    'true': '1',
    'false': '0'
}


def process_value(expression: Value, indent: str, register: str):
    print(f"{indent}{expression}")
    if expression.variable is not None:
        print(f"{indent} mov {register}, [{expression.variable}]\n")
    elif expression.int_value is not None:
        print(f"{indent} mov {register}, {expression.int_value}\n")
    elif expression.char_value is not None:
        print(f"{indent} mov {register}, {expression.char_value}\n")
    elif expression.str_value is not None:
        print(f"{indent} mov {register}, {expression.str_value}\n")
    elif expression.boolean_value is not None:
        print(f"{indent} mov {register}, {boolean_value[expression.boolean_value]}")
    elif expression.array_index is not None:
        print(f"{indent} mov {register}, [{expression.array_name} + {expression.array_index} * 8]\n")


def process_values(expression: Value, indent: str, register: str) -> str:
    assembly_code = ""
    if expression.variable is not None:
        assembly_code += f"{indent} mov {register}, [{expression.variable}]"
    elif expression.int_value is not None:
        assembly_code += f"{indent} mov {register}, {expression.int_value}"
    elif expression.char_value is not None:
        assembly_code += f"{indent} mov {register}, {expression.char_value}"
    elif expression.str_value is not None:
        assembly_code += f"{indent} mov {register}, {expression.str_value}"
    elif expression.boolean_value is not None:
        assembly_code += f"{indent} mov {register}, {boolean_value[expression.boolean_value]}"
    elif expression.array_index is not None and expression.array_name is not None:
        assembly_code += f"{indent} mov {register}, [{expression.array_name} + {expression.array_index} * 8]"
    return assembly_code



def process_conditions(expression, label_body="IF_BODY_0", label_end="IF_END_0"):
    label_counter = 0
    assembly_outputs = []
    def process_or(expression, depth=0, register='rax', or_label='default'):
        nonlocal label_counter
        indent = '    ' * depth
        if isinstance(expression, Value):
            process_value(expression, indent, register)

        elif isinstance(expression, BinaryOperation):
            print(f"{indent}BinaryOperation(operator='{expression.operator}')")
            process_or(expression.left, depth + 1, register='rax')
            process_or(expression.right, depth + 1, register='rbx')

        elif isinstance(expression, LogicalOperation):
            or_label_id = ""
            if expression.operator == '||':
                print(f"{indent}LogicalOperation(operator='{expression.operator}')")
                label_counter += 1
                or_label_id = f"or_label_{label_counter}"
                print(f"{indent}{or_label_id}'")
                if isinstance(expression.left, Value):
                    process_or(expression.left, depth + 1)
                    print(f"{indent} cmp rax, ")
                    print(f"{indent} jne {label_body}")
                    print(f"{indent} jmp {label_end}")
                else:
                    process_or(expression.left, depth + 1)
                if isinstance(expression.right, Value):
                    process_or(expression.right, depth + 1)
                    print(f"{indent} test rax, ")
                    print(f"{indent} jnz {label_body}ff")
                    print(f"{indent} jmp {label_end}ff")
                else:
                    process_or(expression.right, depth + 1)
                print(f"{indent}{or_label_id}")
            #elif expression.operator == '&&':
            #    print(f"{indent}LogicalOperation(operator='{expression.operator}')")
            #    print(f"{indent} jne {or_label}")
            #    print_expression(expression.left, depth + 1, or_label=or_label_id)
            #    print(f"{indent} jne {or_label_id}'")
            #    print_expression(expression.right, depth + 1, or_label=or_label_id)


                # print_expression(expression.right, depth + 1, or_label=or_label_id)
            # print(f'{indent}{expression.operator}')
        elif isinstance(expression, UnaryOperation):
            print(f"{indent}UnaryOperation(operator='{expression.operator}')")
            process_or(expression.operand, depth + 1)
        elif isinstance(expression, ArithmeticOperation):
            print(f"{indent}ArithmeticOperation(operator='{expression.operator}')")
            process_or(expression.left, depth + 1)
            process_or(expression.right, depth + 1)
        elif isinstance(expression, RelationalOperation):
            print(f"{indent}RelationalOperation(operator='{expression.operator}')")
            process_or(expression.left, depth + 1, register='rax')
            process_or(expression.right, depth + 1, register='rbx')
            print(f"{indent} cmp rax, rbx")
            print(f"{indent} jne {label_body}")
            print(f"{indent} jmp {label_end}")


    def process_and(expression, depth=0, register='rax', or_label='default'):
        # nonlocal or_label_id
        nonlocal label_counter
        indent = '    ' * depth
        if isinstance(expression, Value):
            process_value(expression, indent, register)

        elif isinstance(expression, BinaryOperation):
            print(f"{indent}BinaryOperation(operator='{expression.operator}')")
            process_and(expression.left, depth + 1, register='rax')
            process_and(expression.right, depth + 1, register='rbx')

        elif isinstance(expression, LogicalOperation):
            or_label_id = ""
            #if expression.operator == '||':
                # print(f"{indent}LogicalOperation(operator='{expression.operator}')")
            #    label_counter += 1
            #    or_label_id = f"or_label_{label_counter}"
                # print(f"{indent}{or_label_id}'")
            #    process_and(expression.left, depth + 1, or_label=or_label_id)
                # print(f"{indent}{or_label_id}'")
            #    process_and(expression.right, depth + 1, or_label=or_label_id)
            if expression.operator == '||':
                process_and(expression.left, depth + 1, or_label=or_label_id)
                process_and(expression.right, depth + 1, or_label=or_label_id)
            if expression.operator == '&&':
                print(f"{indent}LogicalOperation(operator='{expression.operator}')")
                print(f"{indent} jne {or_label}")
                process_and(expression.left, depth + 1, or_label=or_label_id)
                print(f"{indent} jne {or_label_id}'")
                process_and(expression.right, depth + 1, or_label=or_label_id)


            # print_expression(expression.right, depth + 1, or_label=or_label_id)
            # print(f'{indent}{expression.operator}')
        elif isinstance(expression, UnaryOperation):
            print(f"{indent}UnaryOperation(operator='{expression.operator}')")
            process_and(expression.operand, depth + 1)
        elif isinstance(expression, ArithmeticOperation):
            print(f"{indent}ArithmeticOperation(operator='{expression.operator}')")
            process_and(expression.left, depth + 1)
            process_and(expression.right, depth + 1)
        elif isinstance(expression, RelationalOperation):
            print(f"{indent}RelationalOperation(operator='{expression.operator}')")
            process_and(expression.left, depth + 1, register='rax')
            process_and(expression.right, depth + 1, register='rbx')
            print(f"{indent} cmp rax, rbx")
            print(f"{indent} jne {or_label}")

    process_or(expression)
    #print("\n\n\n\n")
    exit(0)
    process_and(expression)

# process_conditions(structured_data)

'''
if 'value' in node:
    value_info = node['value']
    # Erweitern Sie diese Logik um die Array-Verarbeitung
    if 'variable' in value_info:
        return Value(variable=value_info['variable'])
    elif 'int_value' in value_info:
        return Value(int_value=value_info['int_value'])
    elif 'boolean_value' in value_info:
        return Value(boolean_value=value_info['boolean_value'])
    elif 'char_value' in value_info:
        return Value(char_value=value_info['char_value'])
    elif 'str_value' in value_info:
        return Value(str_value=value_info['str_value'])
    elif 'array' in value_info:
        return Value(array_name=value_info['array'], array_index=value_info.get('index'))
'''


def process_condition1(expression, label_end="IF_END_0"):
    assembly_code = []
    label_counter = 0

    def generate_code(expr, register='rax', next_register='rbx', is_root=True):
        nonlocal label_counter
        if isinstance(expr, Value):
            if expr.variable:
                return [f"\tmov {register}, [{expr.variable}]"]
            elif expr.int_value is not None:
                return [f"\tmov {register}, {expr.int_value}"]
            elif expr.array_name and expr.array_index is not None:
                return [f"\tmov {register}, [{expr.array_name} + {expr.array_index * 4}]"]

        elif isinstance(expr, BinaryOperation):
            commands = generate_code(expr.left, register) + generate_code(expr.right, next_register)
            commands += [f"cmp {register}, {next_register}"]
            comparison_code = {
                '==': '\tje',
                '!=': '\tjne',
                '<': '\tjl',
                '>': '\tjg',
                '<=': '\tjle',
                '>=': '\tjge'
            }[expr.operator]
            next_label = f"check_{label_counter}" if not is_root else label_end
            label_counter += 1
            commands += [f"{comparison_code} {next_label}"]
            return commands

        elif isinstance(expr, LogicalOperation):
            left_commands = generate_code(expr.left, register, next_register, False)
            right_commands = generate_code(expr.right, next_register, register, False)
            if expr.operator == '&&':
                mid_label = f"LBL_FALSE_{label_counter}"
                end_label = f"LBL_END_{label_counter}" if not is_root else label_end
                label_counter += 1
                return (left_commands + [f"\ttest {register}, {register}", f"\tjz {mid_label}"] +
                        right_commands + [f"\ttest {next_register}, {next_register}", f"\tjz {mid_label}",
                                          f"\tjmp {end_label}", f"{mid_label}:"])
            elif expr.operator == '||':
                mid_label = f"LBL_TRUE_{label_counter}"
                end_label = f"LBL_END_{label_counter}" if not is_root else label_end
                label_counter += 1
                return (left_commands + [f"\ttest {register}, {register}", f"\tjnz {mid_label}"] +
                        right_commands + [f"\ttest {next_register}, {next_register}", f"\tjnz {mid_label}",
                                          f"\tjmp {end_label}", f"{mid_label}:"])

        # elif isinstance(expr, UnaryOperation):
        #    operand_code = generate_code(expr.operand, register, next_register, False)
        #    if expr.operator == '!':
        #        return operand_code + [f"\tnot {register}"]
        #    elif expr.operator == '-':
        #        return operand_code + [f"\tneg {register}"]

        elif isinstance(expr, ArithmeticOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            op_code = {
                '+': '\tadd',
                '-': '\tsub',
                '*': '\timul',
                '/': '\tdiv',
                '%': '\tmod'  # Handle as per x86 architecture specifics
            }[expr.operator]
            return left_code + right_code + [f"{op_code} {register}, {next_register}"]

        elif isinstance(expr, RelationalOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            op_code = {
                '==': '\tje',
                '!=': '\tjne',
                '<': '\tjl',
                '>': '\tjg',
                '<=': '\tjle',
                '>=': '\tjge'
            }[expr.operator]
            next_label = f"check_{label_counter}" if not is_root else label_end
            label_counter += 1
            return left_code + right_code + [f"\tcmp {register}, {next_register}", f"{op_code} {next_label}"]

        return []

    assembly_code.extend(generate_code(expression))
    return "\n".join(assembly_code)


def process_condition2(expression, label_end="IF_END_0"):
    assembly_code = []
    label_counter = 0

    def generate_code(expr, register='rax', next_register='rbx', is_root=True):
        nonlocal label_counter
        if isinstance(expr, Value):
            if expr.variable:
                return [f"\tmov {register}, [{expr.variable}]"]
            elif expr.int_value is not None:
                return [f"\tmov {register}, {expr.int_value}"]
            elif expr.array_name and expr.array_index is not None:
                return [f"\tmov {register}, [{expr.array_name} + {expr.array_index * 4}]"]

        elif isinstance(expr, BinaryOperation) or isinstance(expr, RelationalOperation):
            left_code = generate_code(expr.left, register)
            right_code = generate_code(expr.right, next_register)
            commands = left_code + right_code
            commands += [f"\tcmp {register}, {next_register}"]
            comparison_code = {
                '==': '\tje',
                '!=': '\tjne',
                '<': '\tjl',
                '>': '\tjg',
                '<=': '\tjle',
                '>=': '\tjge'
            }[expr.operator]
            next_label = f"check_{label_counter}" if not is_root else label_end
            label_counter += 1
            commands += [f"{comparison_code} {next_label}"]
            return commands

        elif isinstance(expr, LogicalOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            if expr.operator == '&&':
                mid_label = f"LBL_FALSE_{label_counter}"
                end_label = f"LBL_END_{label_counter}" if not is_root else label_end
                label_counter += 1
                return left_code + [f"\tjmp {mid_label}"] + right_code + [f"\tjmp {end_label}", f"{mid_label}:"]

            elif expr.operator == '||':
                mid_label = f"LBL_TRUE_{label_counter}"
                end_label = f"LBL_END_{label_counter}" if not is_root else label_end
                label_counter += 1
                return left_code + [f"\tjmp {end_label}"] + right_code + [f"\tjmp {end_label}", f"{mid_label}:"]

        elif isinstance(expr, ArithmeticOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            op_code = {
                '+': '\tadd',
                '-': '\tsub',
                '*': '\timul',
                '/': '\tdiv',
                '%': '\tmod'  # Handle as per x86 architecture specifics
            }[expr.operator]
            return left_code + right_code + [f"{op_code} {register}, {next_register}"]

        return []

    assembly_code.extend(generate_code(expression))
    return "\n".join(assembly_code)


def process_condition3(expression, label_end="IF_END_0"):
    assembly_code = []
    label_counter = 0

    def generate_code(expr, register='rax', next_register='rbx', is_root=True):
        nonlocal label_counter
        if isinstance(expr, Value):
            if expr.variable:
                return [f"mov {register}, [{expr.variable}]"]
            elif expr.int_value is not None:
                return [f"mov {register}, {expr.int_value}"]
            elif expr.array_name and expr.array_index is not None:
                return [f"mov {register}, [{expr.array_name} + {expr.array_index * 4}]"]

        elif isinstance(expr, BinaryOperation) or isinstance(expr, RelationalOperation):
            left_code = generate_code(expr.left, register)
            right_code = generate_code(expr.right, next_register)
            commands = left_code + right_code
            commands += [f"cmp {register}, {next_register}"]
            comparison_code = {
                '==': 'je',
                '!=': 'jne',
                '<': 'jl',
                '>': 'jg',
                '<=': 'jle',
                '>=': 'jge'
            }[expr.operator]
            next_label = f"check_{label_counter}" if not is_root else label_end
            label_counter += 1
            commands += [f"{comparison_code} {next_label}"]
            return commands

        elif isinstance(expr, LogicalOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            mid_label = f"LBL_{'FALSE' if expr.operator == '&&' else 'TRUE'}_{label_counter}"
            end_label = f"LBL_END_{label_counter}" if not is_root else label_end
            label_counter += 1

            # Fix Logical Jump Logic
            if expr.operator == '&&':
                return left_code + [f"je {mid_label}"] + right_code + [f"jmp {end_label}", f"{mid_label}: {right_code}"]
            elif expr.operator == '||':
                return left_code + [f"jne {mid_label}"] + right_code + [f"jmp {end_label}",
                                                                        f"{mid_label}: {right_code}"]

        elif isinstance(expr, ArithmeticOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            op_code = {
                '+': 'add',
                '-': 'sub',
                '*': 'imul',
                '/': 'div',
                '%': 'mod'
            }[expr.operator]
            return left_code + right_code + [f"{op_code} {register}, {next_register}"]

        return []

    assembly_code.extend(generate_code(expression))
    return "\n".join(assembly_code)


def process_condition33(expression, label_end="IF_END_0"):
    assembly_code = []
    label_counter = 0

    def generate_code(expr, register='rax', next_register='rbx', is_root=True):
        nonlocal label_counter
        commands = []
        logic_label_base = f"LOGIC_{label_counter}"
        check_label = f"check_{label_counter}"

        print(f"Debug: Processing {expr} with {register}, {next_register}, label: {logic_label_base}")

        if isinstance(expr, Value):
            load_instr = f"mov {register}, [{expr.variable}]" if expr.variable else f"mov {register}, {expr.int_value}"
            commands.append(load_instr)
            print(f"Debug: {load_instr}")

        elif isinstance(expr, RelationalOperation):
            left_code = generate_code(expr.left, register)
            right_code = generate_code(expr.right, next_register)
            commands += left_code + right_code
            commands.append(f"cmp {register}, {next_register}")
            comparison_instr = comparison_code[expr.operator] + f" {check_label}"
            commands.append(comparison_instr)
            label_counter += 1
            commands.append(f"{check_label}:")
            print(f"Debug: {comparison_instr}")

        elif isinstance(expr, LogicalOperation):
            left_code = generate_code(expr.left, register, next_register, False)
            right_code = generate_code(expr.right, next_register, register, False)
            commands += left_code
            logic_jump = jump_cmds[expr.operator] + f" {logic_label_base}"
            commands.append(logic_jump)
            commands += right_code
            commands.append(f"{logic_label_base}:")
            label_counter += 1
            print(f"Debug: {logic_jump}")

        if not is_root:
            commands.append(f"jmp {label_end}")
            print(f"Debug: Jump to {label_end}")

        return commands

    assembly_code.extend(generate_code(expression, is_root=True))
    return "\n".join(assembly_code)


# Helper dictionaries for jump commands and comparison codes


jump_cmds = {
    '&&': '\tjne',
    '||': '\tje'
}


def process_condition4(expression, label_body="IF_BODY_0", label_end="IF_END_0", label_or="LABEL_OR"):
    assembly_code = ["if_start_0:"]
    label_counter = 0

    def generate_code(expr, register='rax', next_register='rbx', direct_follow=False):
        nonlocal label_counter
        commands = []

        if isinstance(expr, Value):
            if expr.variable:
                commands.append(f"    mov {register}, [{expr.variable}]")
            elif expr.int_value is not None:
                commands.append(f"    mov {register}, {expr.int_value}")
            elif expr.array_name and expr.array_index is not None:
                commands.append(f"    mov {register}, [{expr.array_name} + {expr.array_index * 4}]")

        elif isinstance(expr, RelationalOperation):
            left_code = generate_code(expr.left, register)
            right_code = generate_code(expr.right, next_register)
            commands += left_code + right_code
            commands.append(f"    cmp {register}, {next_register}")
            if expr.operator in ['==', '>', '!=', '<', '<=', '>=']:
                if direct_follow:
                    commands.append(f"    {comparison_code[expr.operator]} {label_body}")
                    commands.append(f"    jne {label_or}")
                else:
                    check_label = f"check_{label_counter}"
                    label_counter += 1
                    commands.append(f"    {comparison_code[expr.operator]} {check_label}")
                    commands.append(f"    {check_label}:")

        elif isinstance(expr, LogicalOperation):
            if expr.operator == '&&':
                for sub_expr in [expr.left, expr.right]:
                    sub_commands = generate_code(sub_expr, register, next_register, direct_follow=True)
                    commands += sub_commands
            elif expr.operator == '||':
                commands.append(f"    jmp {label_or}")
                commands.append(f"{label_or}:")
                for sub_expr in [expr.left, expr.right]:
                    sub_commands = generate_code(sub_expr, register, next_register)
                    commands += sub_commands
                    commands.append(f"    je {label_body}")
                commands.append(f"    jmp {label_end}")

        return commands

    assembly_code += generate_code(expression)
    assembly_code.append(f"{label_body}:")
    assembly_code.append("    ; Code block for if body")
    assembly_code.append(f"{label_end}:")
    assembly_code.append("    ; End of the conditional structure")

    return "\n".join(assembly_code)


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
    '==': 'jne',
    '!=': 'je',
    '<': 'jg',
    '>': 'jl',
    '<=': 'jge',
    '>=': 'jle'
}

# Example structured data from your description
# assembly_output = process_condition4(structured_data, "IF_END_0")
# print(assembly_output)

'''
elif isinstance(expr, LogicalOperation):
    left_commands = generate_code(expr.left, register, next_register, False)
    right_commands = generate_code(expr.right, next_register, register, False)
    if expr.operator == '&&':
        mid_label = f"LBL_FALSE_{label_counter}"
        end_label = f"LBL_END_{label_counter}" if not is_root else label_end
        label_counter += 1
        return left_commands + [f"\ttest {register}, {register}", f"\tjz {mid_label}"] + right_commands + [
            f"\ttest {next_register}, {next_register}", f"\tjz {mid_label}", f"\tjmp {end_label}", f"{mid_label}:"]
    elif expr.operator == '||':
        mid_label = f"LBL_TRUE_{label_counter}"
        end_label = f"LBL_END_{label_counter}" if not is_root else label_end
        label_counter += 1
        return left_commands + [f"\ttest {register}, {register}", f"\tjnz {mid_label}"] + right_commands + [
            f"\ttest {next_register}, {next_register}", f"\tjnz {mid_label}", f"\tjmp {end_label}", f"{mid_label}:"]
'''

'''

# If Else Statement
# Condition (x == 5 && y != 5 && boolean_value && a_1_to_5[2] > 2 || !boolean_value)
if_start_0:
    # Check if x == 5
    mov rax, [x]
    cmp rax, 5
    jne check_boolean_negation  # Springt zur Prüfung der Negation, wenn x != 5

    # Check if y != 5
    mov rax, [y]
    cmp rax, 5
    je check_boolean_negation   # Springt zur Prüfung der Negation, wenn y == 5

    # Check if boolean_value is true
    movzx rax, byte ptr [boolean_value]
    test rax, rax
    jz check_boolean_negation   # Springt zur Prüfung der Negation, wenn boolean_value Falsch ist (boolean)


    # Check if a_1_to_5[2] > 2
    mov rsi, [a_1_to_5 + 2 * 8]
    call print_integer
    mov rax, [a_1_to_5 + 2 * 8]
    cmp rax, 2
    jle check_boolean_negation  # Springt zur Prüfung der Negation, wenn der Array-Wert <= 2

    # Print str_value: Alle Bedingungen sind erfüllt.\n
    lea rsi, [str_1_0]
    call print_string

    jmp else_end_0


check_boolean_negation:
    # Check negation of boolean_value
    # (!boolean_value)
    movzx rax, byte ptr [boolean_value]
    test rax, rax
    jnz else_start_0
    lea rsi, [str_1_0]
    call print_string
    jmp else_end_0

else_start_0:

    # Print str_value: Nicht alle Bedingungen sind erfüllt.\n
    lea rsi, [str_2_0]
    call print_string

else_end_0:








'''
