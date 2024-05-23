from src.data_storage import load_data_from_json, save_data_in_json_format

class CodeGenerator:
    def __init__(self):
        self.ast = None

    def load_ast(self, input_file):
        self.ast = load_data_from_json(input_file)
        print("Semantically checked AST loaded for code generation.")

    def generate_code(self):
        if not self.ast:
            # Ensure there is an AST to generate code from; raise an error if not.
            raise Exception("No AST loaded. Please load an AST before generating code.")

        # Start the assembly code with standard x86-64 syntax and data section declarations.
        assembly_code = ".intel_syntax noprefix\n"
        assembly_code += ".section .data\n"
        assembly_code += ".globl _start\n"

        # Process each node in the AST declarations to generate data section entries.
        for node in self.ast.get('declarations', []):
            assembly_code += self.process_node(node)

        # Start the text section and define the main function.
        assembly_code += "\n.section .text\n"
        assembly_code += ".globl main\n"
        assembly_code += "main:\n"
        assembly_code += "    mov rsp, rbp\n" # Set up the base pointer for the stack frame.

        # Evaluate each initialization expression and store the result of the last one.
        final_expression_result = "0"
        for node in self.ast.get('declarations', []):
            if node.get('init'):
                expr_result = self.process_expression(node['name'], node['init'])
                if expr_result:
                    final_expression_result = expr_result # Keep the last result to return.

        # Move the final expression result into the EAX register, used for the return value.
        assembly_code += f"    mov eax, {final_expression_result}    # Set final result to eax\n"
        assembly_code += "    mov rsp, rbp\n" # Restore the stack pointer.
        assembly_code += "    pop rbp\n" # Pop the base pointer off the stack.
        assembly_code += "    ret\n" # Return from the main function.
        assembly_code += "_start:\n"
        assembly_code += "    call main\n"
        assembly_code += "    mov eax, 1\n"
        assembly_code += "    xor edi, edi\n"
        assembly_code += "    syscall           # System call to exit\n"

        return assembly_code

    def process_node(self, node):
        if node['type'] in ['integer', 'string']:
            # Set default value based on variable type; integers default to '0', strings to an empty string.
            value = '0' if node['type'] == 'integer' else '""'
            # Retrieve initialization data, if available.
            init = node.get('init', {})
            # If there's an arithmetic expression in initialization, evaluate it, otherwise use the provided value.
            value = self.evaluate_expression(init) if 'arith_expression' in init else str(init.get('value', value))
            # Determine storage directive based on variable type; integers use 'dd', strings use 'db'.
            storage = 'dd' if node['type'] == 'integer' else 'db'
            # Return assembly code declaring the variable with the appropriate storage directive and value.
            return f"{node['name']} {storage} {value}\n"
        # If the node type isn't handled, return an empty string.
        return ""

    def process_expression(self, expression):
        # Evaluate the arithmetic expression if present, otherwise return '0'.
        return self.evaluate_expression(expression['arith_expression']) if 'arith_expression' in expression else "0"

    def evaluate_expression(self, expr):
        # Directly return the value if it's a simple value expression.
        if 'value' in expr:
            return expr['value']
        # Recursively evaluate the left part of the expression.
        left = self.evaluate_expression(expr['left'])
        # Recursively evaluate the right part of the expression.
        right = self.evaluate_expression(expr['right'])
        # Retrieve the operator; default to '+' if not specified.
        op = expr.get('operator', '+')
        # Map arithmetic operators to their corresponding assembly instructions.
        operation_map = {'+': 'add', '-': 'sub', '*': 'imul', '/': 'idiv'}
        # Return the assembly instruction that applies the operator to left and right operands.
        return f"{operation_map[op]} {left}, {right}"

    def save_assembly_code(self, code, output_file):
        # Open the output file in write mode.
        with open(output_file, 'w') as file:
            # Write the generated assembly code to the file.
            file.write(code)
        # Print a message indicating where the assembly code has been saved.
        print(f"Assembly code saved in {output_file}")
