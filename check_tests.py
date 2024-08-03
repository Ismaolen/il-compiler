import os
import subprocess

from logger.logger import print_status, Level, set_log_level
from src.grammar import Parser
from src.semantics import SemanticAnalyzer
from src.codegen import CodeGenerator
from src.data_storage import load_data_from_json


def main():
    # Path details

    set_log_level(2)

    grammar_path = 'grammar/bminor.tx'
    # source_code_path = 'examples/example.bminor'
    # source_code_path = 'examples/tests/2_while_tests.bminor'
    source_code_path = 'examples/tests/functions_tests.bminor'
    # source_code_path = 'tests/tests/implementation_status/good103.bminor'
    ast_output_path = 'data/json_asts/ast.json'
    # sem_checked_ast_output_path = 'data/json_asts/sem_checked_ast.json'
    assembly_output_path = 'data/assembly/output.s'

    # Creating and using the parser
    parser = Parser(grammar_path)
    parser.load_grammar()
    parser.parse(source_code_path)

    parser.save_ast(ast_output_path)

    data = load_data_from_json(ast_output_path)
    print_status(data, True)


    # Carrying out the semantic analysis
    semantic_analyzer = SemanticAnalyzer()
    semantic_analyzer.load_ast(ast_output_path)
    semantic_analyzer.analyze()
    # semantic_analyzer.save_sem_checked_ast(sem_checked_ast_output_path)

    data = load_data_from_json(ast_output_path)
    print_status(data, True)

    # Generate the assembly code
    code_generator = CodeGenerator()
    code_generator.load_ast(ast_output_path)
    assembly_code = code_generator.generate_code()
    code_generator.save_assembly_code(assembly_code, assembly_output_path)

    # Log the generated assembly code to console for review
    print_status("Generated Assembly Code:\n", True)
    # print_status(f"\n{assembly_code}", True)
    #print_status("Compilation completed. The assembly code has been saved.", True)

    # Build and run the assembly code
    # print("Current directory:", os.getcwd())
    subprocess.run(["executor/build_and_run.sh"])



if __name__ == '__main__':
    main()