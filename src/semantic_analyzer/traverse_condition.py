from functools import reduce
from typing import Counter

from dataclasses import dataclass


@dataclass
class Value:
    variable: str = None
    int_value: int = None
    boolean_value: bool = None
    char_value: str = None
    str_value: str = None
    array_name: str = None
    array_index: str = None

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
            print(self.array_index)
            attrs.append(f"array='{self.array_name}', array_index='{self.array_index}'")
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
            if value_info.get('index') is not None:
                return Value(array_name=value_info['array'], array_index=str(value_info.get('index')))
            elif value_info.get('variable_index') is not None:
                return Value(array_name=value_info['array'], array_index=str(value_info.get('variable_index')))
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
