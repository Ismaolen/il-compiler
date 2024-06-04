import json

from logger.logger import print_status
from src.data_storage import load_data_from_json


class CodeGenerator:
    def __init__(self):
        self.data = None
        self.code = ""

    def load_ast(self, input_file):
        self.data = load_data_from_json(input_file)
        print("Semantically checked AST loaded for code generation.")

    def generate_code(self):
        self.initialize_data_section()
        self.initialize_text_section()
        return self.code

    def initialize_data_section(self):
        self.code += ".intel_syntax noprefix\n"
        self.code += ".section .data\n"
        for declaration in self.data["declarations"]:
            if declaration["init"] == "None":
                # Initialisierung mit 0 für Variablen ohne spezifischen Initialwert
                self.code += f"{declaration['name']}: .long 0          # Deklaration der Variable {declaration['name']}\n"
            else:
                # Behandle arithmetischen Ausdruck oder einfache Initialisierung
                init_value = self.handle_arithmetic_expression(declaration["init"])
                self.code += f"{declaration['name']}: .long {init_value}         # Deklaration und Initialisierung der Variable {declaration['name']}\n"
        self.code += 'buffer: .asciz "Ergebnis: %d\\n"  # Format-String für printf\n'

    def initialize_text_section(self):
        self.code += "\n.section .text\n"
        self.code += ".globl _start\n"
        self.code += ".extern printf\n"
        self.code += ".extern exit\n"
        self.code += "_start:\n"
        # Generiere Code für Berechnungen basierend auf der ersten 't'-Variable in den Deklarationen
        for declaration in self.data["declarations"]:
            if declaration["name"] == "t" and declaration["init"] != "None":
                self.code += self.generate_computation_code(declaration["init"], declaration["name"])
        self.code += "    call exit       # Beende das Programm mit dem Rückgabewert\n"

    def handle_arithmetic_expression(self, init):
        if "arith_expression" in init:
            expr = init["arith_expression"]
            result = self.resolve_expression(expr)
            return result
        return "0"

    def resolve_expression(self, expr):
        # Improved implementation to handle both integer and string types for values
        if "left" in expr:
            # Check and resolve the left side value
            left_value = expr["left"]["factor"]["simple"]["value"]
            if isinstance(left_value, str) and left_value.isdigit():
                result = int(left_value)
            elif isinstance(left_value, int):
                result = left_value
            else:
                # Handle variable names or other types appropriately here
                result = 0  # Placeholder, needs implementation for variables

            # Process operators and right-hand values
            for op, right in zip(expr["operator"], expr["right"]):
                right_value = right["factor"]["simple"]["value"]
                if isinstance(right_value, str) and right_value.isdigit():
                    right_val = int(right_value)
                elif isinstance(right_value, int):
                    right_val = right_value
                else:
                    right_val = 0  # Placeholder, needs implementation for variables

                # Apply the operator to the result
                # if op == "+":
                #    result += right_val
                # elif op == "-":
                #    result -= right_val
                # elif op == "*":
                #    result *= right_val
                # elif op == "/":
                #    result = int(result / right_val)  # Ensure integer division
                result = right_val

        else:
            result = 0  # Default to 0 if the expression format is unexpected

        return result





    def generate_computation_code(self, init, result_var):
        code = ""
        if "arith_expression" in init:
            expr = init["arith_expression"]
            code += f"    mov eax, [{expr['left']['factor']['simple']['value']}]    # eax = {expr['left']['factor']['simple']['value']}\n"
            for op, right in zip(expr["operator"], expr["right"]):
                if op == "+":
                    code += f"    add eax, [{right['factor']['simple']['value']}]    # eax += {right['factor']['simple']['value']}\n"
                elif op == "-":
                    code += f"    sub eax, [{right['factor']['simple']['value']}]    # eax -= {right['factor']['simple']['value']}\n"
                elif op == "*":
                    code += f"    imul eax, [{right['factor']['simple']['value']}]    # eax -= {right['factor']['simple']['value']}\n"
                elif op == "/":
                    code += f"    idiv eax, [{right['factor']['simple']['value']}]    # eax -= {right['factor']['simple']['value']}\n"
        code += f"    mov [{result_var}], eax    # Speichern des Ergebnisses in {result_var}\n"
        code += "    mov esi, eax    # Wert, der gedruckt werden soll\n"
        code += "    lea rdi, [buffer]  # Adresse des Format-Strings\n"
        code += "    xor eax, eax    # Anzahl der Gleitkomma-Argumente auf 0 setzen\n"
        code += "    call printf     # printf(\"Ergebnis: %d\\n\", eax)\n"
        code += f"   mov eax, [{result_var}]    # Lade den Rückgabewert in eax\n"
        code += "    mov edi, eax    # Kopiere eax nach edi für den Exit-Code\n"
        return code

    def save_assembly_code(self, code, output_file):
        # Open the output file in write mode.
        with open(output_file, 'w+') as file:
            # Write the generated assembly code to the file.
            file.write(code)
        # Print a message indicating where the assembly code has been saved.
        print_status(f"Assembly code saved in {output_file}", True)
